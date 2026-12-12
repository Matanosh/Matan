"""צורת ממצא אחידה. כל מי שמייצר ממצאים (אדם, סקריפט, מודל AI) כותב בצורה הזו,
והכותב לא צריך לדעת מאיפה הם הגיעו."""
import json
from dataclasses import dataclass

FIX = "fix"    # מעקב שינויים
FLAG = "flag"  # הערה בשוליים


@dataclass
class Finding:
    para_id: int
    start: int          # מיקום התו הראשון בטקסט הפסקה
    end: int            # מיקום אחרי התו האחרון
    before: str
    after: str          # בסימון: החלופה המוצעת ("" אם אין)
    action: str         # FIX / FLAG
    category: str       # שם קצר שמופיע בהערה ובסיכום
    reason: str = ""
    source: str = ""


def load_findings(path, paras):
    """קורא ממצאים מ-JSON. אם אין start - מאתר את before בטקסט הפסקה (המופע הראשון),
    כך שמי שמייצר ממצאים לא חייב לספור תווים. ממצא שלא נמצא - מוחזר בנפרד."""
    texts = {p.id: p.text for p in paras}
    found, missing = [], []
    for raw in json.loads(open(path, encoding="utf-8").read()):
        pid, before = int(raw["para_id"]), raw["before"]
        text = texts.get(pid)
        start = raw.get("start")
        if start is None and text is not None:
            start = text.find(before)
        if text is None or start is None or start < 0 or text[start:start + len(before)] != before:
            missing.append(raw)
            continue
        action = raw.get("action", FIX)
        if action not in (FIX, FLAG):
            raise ValueError(f"action חייב להיות '{FIX}' או '{FLAG}', התקבל: {action}")
        found.append(Finding(pid, start, start + len(before), before, raw.get("after", ""),
                             action, raw.get("category", ""), raw.get("reason", ""),
                             raw.get("source", "")))
    return found, missing
