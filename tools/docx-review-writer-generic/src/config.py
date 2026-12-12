"""הגדרות. כל מה שאישי נקרא מ-.env שבתיקיית הכלי - ראו .env.example."""
import os
import sys
from pathlib import Path

from dotenv import load_dotenv

# בטרמינל של Windows הודעות בעברית יוצאות משובשות בלי זה
sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
load_dotenv(ROOT / ".env")


def _env(name, default):
    # placeholder שלא מולא ({{...}}) נחשב כאילו השורה ריקה - שלא יופיע ב-Word כמו שהוא
    value = os.environ.get(name, "")
    return default if not value or value.startswith("{{") else value


# השם שמופיע ליד כל שינוי וכל הערה ב-Word
AUTHOR = _env("REVIEW_AUTHOR", "בודק")
INITIALS = _env("REVIEW_INITIALS", "ב")
SUMMARY_TITLE = _env("SUMMARY_TITLE", "סיכום בקרה")
FLAG_MARK = _env("FLAG_MARK", "⚑")
SUGGESTION_LABEL = _env("SUGGESTION_LABEL", "הצעה")
OUTPUT_SUFFIX = _env("OUTPUT_SUFFIX", " - נבדק")

LABEL_DOC_START = _env("LABEL_DOC_START", "תחילת המסמך")
LABEL_HEADING = _env("LABEL_HEADING", "כותרת")
LABEL_TABLE = _env("LABEL_TABLE", "טבלה")
LABEL_PARAGRAPH = _env("LABEL_PARAGRAPH", "פסקה")
