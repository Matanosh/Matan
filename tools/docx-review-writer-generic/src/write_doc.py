"""כתיבת העותק: תיקונים במעקב שינויים, סימונים כהערות בשוליים, והערת סיכום.

python-docx יודעת להוסיף הערות, אבל לא מעקב שינויים - אותו כותבים ישירות ב-XML של Word
(w:del / w:ins). הערה ומעקב שינויים נעוגנים רק על ריצות טקסט שלמות, ולכן קודם
"מבודדים" את הקטע: מפצלים ריצות כך שהקטע יתחיל ויסתיים בגבול של ריצה.
"""
import copy
import difflib
from collections import defaultdict
from datetime import datetime, timezone

from docx import Document
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.text.run import Run

import config
from config import AUTHOR, INITIALS
from docx_text import para_runs, read_paragraphs
from findings import FIX, FLAG, Finding

# ילדים של ריצה שנספרים בטקסט של python-docx, בדיוק לפי CT_R.text
TEXT_TAGS = {qn(t) for t in ("w:br", "w:cr", "w:noBreakHyphen", "w:ptab", "w:t", "w:tab")}


def _child_len(child):
    return len(str(child)) if child.tag in TEXT_TAGS else 0


def _split_run(r, k):
    """מפצל ריצה בתו k. מחזיר את הריצה השנייה (החדשה), שנוספת מיד אחרי r."""
    r2 = copy.deepcopy(r)
    r.addnext(r2)
    for run, keep_first in ((r, True), (r2, False)):
        pos = 0
        for child in list(run):
            if child.tag == qn("w:rPr"):
                continue
            n = _child_len(child)
            # ילד בלי טקסט (תמונה, שדה) נשאר רק בחצי שבו הוא מופיע
            in_first = pos + n <= k if n else pos <= k
            if pos < k < pos + n:
                child.text = child.text[:k - pos] if keep_first else child.text[k - pos:]
                child.set(qn("xml:space"), "preserve")
            elif in_first != keep_first:
                run.remove(child)
            pos += n
    return r2


def _isolate(p, start, end):
    """מחזיר את רשימת הריצות שמכסות בדיוק את [start, end)."""
    for boundary in (start, end):
        pos = 0
        for r in para_runs(p._p):
            n = len(r.text)
            if pos < boundary < pos + n:
                _split_run(r, boundary - pos)
                break
            pos += n
    out, pos = [], 0
    for r in para_runs(p._p):
        n = len(r.text)
        if n and start <= pos and pos + n <= end:
            out.append(r)
        pos += n
    return out


class _Ids:
    """מספרים ייחודיים למעקב שינויים, מעל מה שכבר קיים במסמך."""

    def __init__(self, doc):
        existing = [int(e.get(qn("w:id"))) for e in doc.element.body.iter()
                    if e.tag in (qn("w:ins"), qn("w:del")) and e.get(qn("w:id"), "").isdigit()]
        self.n = max(existing, default=0) + 1000

    def next(self):
        self.n += 1
        return str(self.n)


def _revision(tag, ids, date):
    el = OxmlElement(tag)
    el.set(qn("w:id"), ids.next())
    el.set(qn("w:author"), AUTHOR)
    el.set(qn("w:date"), date)
    return el


def _shrink(before, after):
    """מקטין את השינוי לחלק שבאמת משתנה, כדי שבמעקב השינויים יימחק רק מה שצריך."""
    i = 0
    while i < min(len(before), len(after)) and before[i] == after[i]:
        i += 1
    j = 0
    while j < min(len(before), len(after)) - i and before[-1 - j] == after[-1 - j]:
        j += 1
    return i, before[i:len(before) - j], after[i:len(after) - j]


def _apply_fix(p, f, ids, date):
    ops = difflib.SequenceMatcher(None, f.before, f.after, autojunk=False).get_opcodes()
    if all(op in ("equal", "delete") for op, *_ in ops) and sum(op == "delete" for op, *_ in ops) > 1:
        # רק מחיקות במקומות נפרדים (למשל שם שמסירים ממנו מירכאות): כל מחיקה בנפרד, מהסוף
        # להתחלה, כדי שבמעקב השינויים יימחקו רק המירכאות ולא כל השם
        ok = True
        for op, i1, i2, _, _ in reversed(ops):
            if op == "delete":
                part = Finding(f.para_id, f.start + i1, f.start + i2, f.before[i1:i2], "",
                               f.action, f.category, f.reason, f.source)
                ok = _apply_fix(p, part, ids, date) and ok
        return ok
    offset, old, new = _shrink(f.before, f.after)
    start = f.start + offset
    if old:
        runs = _isolate(p, start, start + len(old))
        if not runs:
            return False
        for r in runs:
            for t in r.findall(qn("w:t")):
                t.tag = qn("w:delText")
            d = _revision("w:del", ids, date)
            r.addprevious(d)
            d.append(r)
        rpr = runs[0].find(qn("w:rPr"))
        if new:
            _place(d, _new_insertion(new, rpr, ids, date), ids, after=True)
    elif new:
        # הוספה בלבד, בלי מחיקה: נכנסת לפני התו שבמיקום start
        runs = _isolate(p, start, start + 1)
        if not runs:
            return False
        _place(runs[0], _new_insertion(new, runs[0].find(qn("w:rPr")), ids, date), ids, after=False)
    return True


def _new_insertion(text, rpr, ids, date):
    r = OxmlElement("w:r")
    if rpr is not None:
        r.append(copy.deepcopy(rpr))
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    r.append(t)
    ins = _revision("w:ins", ids, date)
    ins.append(r)
    return ins


def _place(anchor, el, ids, after):
    """שם את el לפני או אחרי העוגן. Word לא מקבל הוספה בתוך הוספה: אם העוגן יושב בתוך
    הוספה קיימת (של מישהו אחר), מפצלים אותה לשתיים ושמים את el ביניהן."""
    parent = anchor.getparent()
    if parent.tag != qn("w:ins"):
        (anchor.addnext if after else anchor.addprevious)(el)
        return
    siblings = list(parent)
    tail = siblings[siblings.index(anchor) + (1 if after else 0):]
    if tail:
        second = copy.deepcopy(parent)
        for child in list(second):
            second.remove(child)
        second.set(qn("w:id"), ids.next())
        second.extend(tail)
        parent.addnext(second)
    parent.addnext(el)
    if not len(parent):
        parent.getparent().remove(parent)


def _comment_text(f):
    text = f"{config.FLAG_MARK} {f.category}: {f.reason}"
    if f.after:
        text += f"\n{config.SUGGESTION_LABEL}: {f.after}"
    return text


def write_review(src_path, out_path, paras, findings):
    doc = Document(str(src_path))
    # הפסקאות נקראות מחדש מהמסמך הזה, באותו סדר שבו נקראו כשנוצרו הממצאים
    live = {p.id: p for p in read_paragraphs(src_path, doc=doc)}
    ids, date = _Ids(doc), datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    by_para = defaultdict(list)
    for f in findings:
        by_para[f.para_id].append(f)

    applied, skipped = [], []
    for pid, items in by_para.items():
        p = live[pid].element
        taken_end = None
        # מהסוף להתחלה: שינוי לא מזיז את המיקומים של מה שלפניו
        for f in sorted(items, key=lambda f: f.start, reverse=True):
            if taken_end is not None and f.end > taken_end:
                skipped.append(f)
                continue
            if f.action == FIX:
                ok = _apply_fix(p, f, ids, date)
            else:
                runs = _isolate(p, f.start, f.end)
                ok = bool(runs)
                if ok:
                    doc.add_comment([Run(runs[0], p), Run(runs[-1], p)],
                                    text=_comment_text(f), author=AUTHOR, initials=INITIALS)
            (applied if ok else skipped).append(f)
            if ok:
                taken_end = f.start

    _add_summary(doc, paras, applied, skipped)
    doc.save(str(out_path))
    return applied, skipped


def _add_summary(doc, paras, applied, skipped):
    address = {p.id: p.address for p in paras}
    fixes = [f for f in applied if f.action == FIX]
    flags = [f for f in applied if f.action == FLAG]
    lines = [f"{config.SUMMARY_TITLE}: {len(fixes)} תיקונים במעקב שינויים, "
             f"{len(flags)} סימונים {config.FLAG_MARK} בשוליים."]
    by_cat = defaultdict(list)
    for f in applied:
        by_cat[f.category].append(f)
    for cat, items in sorted(by_cat.items(), key=lambda kv: -len(kv[1])):
        places = [address[pid] for pid in sorted({f.para_id for f in items})]
        shown = "; ".join(places[:5]) + (f" ועוד {len(places) - 5}" if len(places) > 5 else "")
        lines.append(f"• {cat} - {len(items)} מופעים. {shown}")
    if skipped:
        lines.append(f"לא נכתבו {len(skipped)} ממצאים שחפפו לממצא אחר באותו מקום.")
    first = next(p for p in doc.paragraphs if p.runs)
    doc.add_comment(first.runs[0], text="\n".join(lines), author=AUTHOR, initials=INITIALS)
