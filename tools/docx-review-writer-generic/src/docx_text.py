"""הטקסט של פסקה כפי שהקורא הסופי יראה אותו: כאילו כל מעקב השינויים הקיים כבר אושר.

הקריאה והכתיבה חייבות לספור תווים לפי אותה רשימת ריצות,
אחרת המיקומים לא מתאימים והתיקון נופל על המקום הלא נכון.
"""
from dataclasses import dataclass, field

from docx import Document
from docx.oxml.ns import qn
from docx.table import Table
from docx.text.paragraph import Paragraph

import config

W_P = qn("w:p")
HIDDEN = {qn("w:del"), qn("w:moveFrom")}
HEADING_STYLE_PREFIXES = ("heading", "כותרת", "title")
MAX_HEADING_WORDS = 12


def para_runs(p_elm):
    runs = []
    for r in p_elm.iter(qn("w:r")):
        node = r.getparent()
        while node is not p_elm and node.tag not in HIDDEN and node.tag != W_P:
            node = node.getparent()
        # ריצה בתוך מחיקה קיימת - לא בטקסט הסופי; ריצה בתוך פסקה פנימית (תיבת טקסט) - לא שלנו
        if node is p_elm:
            runs.append(r)
    return runs


def para_text(p_elm):
    return "".join(r.text for r in para_runs(p_elm))


@dataclass
class Para:
    id: int
    address: str
    text: str
    in_table: bool
    element: Paragraph = field(repr=False)


def _is_heading(p: Paragraph) -> bool:
    style = (p.style.name or "").lower() if p.style is not None else ""
    if style.startswith(HEADING_STYLE_PREFIXES):
        return True
    # מסמכים רבים מסמנים כותרת ברמת מתאר במקום בסגנון
    ppr = p._p.pPr
    if ppr is not None and ppr.find(qn("w:outlineLvl")) is not None:
        return True
    # כותרת "ידנית": שורה קצרה מודגשת במקום סגנון כותרת
    text = para_text(p._p).strip()
    runs = [r for r in p.runs if r.text.strip()]
    return (bool(runs) and all(r.bold for r in runs)
            and len(text.split()) <= MAX_HEADING_WORDS and not text.endswith((".", ":")))


def _walk(container):
    """כל הפסקאות לפי סדר המסמך, כולל פסקאות בתוך טבלאות."""
    for block in container.iter_inner_content():
        if isinstance(block, Paragraph):
            yield block, False
        elif isinstance(block, Table):
            for row in block.rows:
                seen = set()
                for cell in row.cells:
                    # תא ממוזג מופיע כמה פעמים בשורה - לקרוא אותו פעם אחת
                    if id(cell._tc) in seen:
                        continue
                    seen.add(id(cell._tc))
                    for inner, _ in _walk(cell):
                        yield inner, True


def read_paragraphs(path, doc=None) -> list[Para]:
    """הפסקאות הלא-ריקות, ממוספרות מ-1. המספור הזה הוא ה-para_id שהממצאים מפנים אליו.

    הכתובת היא כותרת הסעיף האחרונה + מספר הפסקה בתוכו, ולא מספר עמוד:
    עמודים ב-Word זזים ממחשב למחשב, כותרות לא.
    """
    doc = doc or Document(str(path))
    paras, section, n_in_section = [], config.LABEL_DOC_START, 0
    for p, in_table in _walk(doc):
        text = para_text(p._p)
        if not text.strip():
            continue
        if _is_heading(p) and not in_table:
            section, n_in_section = text.strip()[:60], 0
            address = f"{config.LABEL_HEADING}: {section}"
        else:
            n_in_section += 1
            where = f"{config.LABEL_TABLE}, " if in_table else ""
            address = f"{section} ← {where}{config.LABEL_PARAGRAPH} {n_in_section}"
        paras.append(Para(len(paras) + 1, address, text, in_table, p))
    return paras
