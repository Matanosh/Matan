"""נקודת ההרצה. שתי פקודות:

  list   - מפרק מסמך Word לפסקאות ממוספרות (JSON), כדי שמי שמייצר ממצאים ידע לאיזו פסקה להפנות
  write  - מקבל מסמך + קובץ ממצאים ומחזיר עותק עם מעקב שינויים והערות בשוליים

המקור לא משתנה לעולם - נכתב תמיד עותק חדש לידו.
"""
import argparse
import json
import sys
from pathlib import Path

import config
from docx_text import read_paragraphs
from findings import load_findings
from write_doc import write_review


def _free_output_path(src: Path) -> Path:
    out = src.with_name(f"{src.stem}{config.OUTPUT_SUFFIX}{src.suffix}")
    n = 2
    while out.exists():
        out = src.with_name(f"{src.stem}{config.OUTPUT_SUFFIX} ({n}){src.suffix}")
        n += 1
    return out


def cmd_list(args):
    paras = read_paragraphs(args.doc)
    data = [{"para_id": p.id, "address": p.address, "text": p.text} for p in paras]
    text = json.dumps(data, ensure_ascii=False, indent=1)
    if args.out:
        Path(args.out).write_text(text, encoding="utf-8")
        print(f"{len(paras)} פסקאות. נשמר: {args.out}")
    else:
        print(text)


def cmd_write(args):
    src = Path(args.doc)
    if src.suffix.lower() != ".docx":
        sys.exit("הכלי עובד רק על קובצי .docx. מסמך .doc ישן - לשמור קודם בשם כ-.docx.")
    paras = read_paragraphs(src)
    findings, missing = load_findings(args.findings, paras)
    out = Path(args.out) if args.out else _free_output_path(src)
    if out.resolve() == src.resolve():
        sys.exit("קובץ הפלט חייב להיות שונה מהמקור.")
    applied, skipped = write_review(src, out, paras, findings)

    fixes = sum(f.action == "fix" for f in applied)
    print(f"{len(paras)} פסקאות. {fixes} תיקונים, {len(applied) - fixes} הערות, "
          f"{len(skipped)} דולגו (חפיפה).")
    for raw in missing:
        print(f"לא נמצא בפסקה {raw.get('para_id')}: {raw.get('before')!r}")
    print(f"נשמר: {out}")


def main():
    ap = argparse.ArgumentParser(description="כתיבת ממצאים למסמך Word במעקב שינויים והערות")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_list = sub.add_parser("list", help="פסקאות ממוספרות של המסמך, כ-JSON")
    p_list.add_argument("doc")
    p_list.add_argument("--out", help="לשמור לקובץ במקום להדפיס")
    p_list.set_defaults(func=cmd_list)

    p_write = sub.add_parser("write", help="כתיבת עותק עם מעקב שינויים והערות")
    p_write.add_argument("doc")
    p_write.add_argument("findings", help="קובץ JSON עם רשימת הממצאים")
    p_write.add_argument("--out", help="נתיב העותק (ברירת מחדל: ליד המקור, עם סיומת)")
    p_write.set_defaults(func=cmd_write)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
