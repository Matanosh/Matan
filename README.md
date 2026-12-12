# MS Group Global: האתר

האתר של **MS Group Global**, חברת בת של MS Group ([msgp.co.il](https://msgp.co.il)) שמשווקת ויוזמת פרויקטי נדל״ן בחו״ל: קפריסין, פורטוגל, רומניה, גאורגיה, דובאי ועוד.

- **כתובת:** [global.msgp.co.il](https://global.msgp.co.il) (בינתיים פעיל ב־[ms-group-global.onrender.com](https://ms-group-global.onrender.com), ראו [משימות פתוחות](docs/wiki/open-items.md))
- **שפות:** עברית (המקור), אנגלית (`/en/`) וצרפתית (`/fr/`)
- **מטרת האתר:** להיראות כגוף רציני ופרימיום מהרגע הראשון, ולהביא את המבקר להשאיר פנייה לייעוץ. פירוט מלא ב־[PRODUCT.md](PRODUCT.md).

## איך עובדים כאן

בעל האתר עובד דרך Claude ולא מהטרמינל: מבקשים שינוי במילים, Claude מבצע, בודק ומעלה לאוויר.

| רוצים… | אומרים ל־Claude |
|---|---|
| להוסיף פרויקט חדש | "תוסיף פרויקט" (מפעיל את `/add-project`) |
| להעלות שינויים לאוויר | כותבים `/ship` (מכוון: Claude לא מעלה לאוויר בלי בקשה מפורשת) |
| לדעת מה מחכה לטיפול | "מה פתוח?" (מתוך [open-items](docs/wiki/open-items.md)) |

**שלושה כללים שלא עוקפים:**
1. **לא ממציאים כלום.** פרויקטים, מחירים, תשואות, סטטוסים והמלצות מגיעים רק מבעל האתר. לפני העלאה הסוכן `facts-checker` בודק כל טענה.
2. **העברית היא המקור.** הדפים ב־`en/` וב־`fr/` נבנים ממנה אוטומטית. עריכה ישירה שלהם נחסמת, והתרגום מתעדכן לבד אחרי כל שינוי בעברית.
3. **כל שינוי נבדק לפני העלאה:** טלפון ומחשב, בשלוש השפות, כולל נגישות.

## מבנה התיקיות

```
index.html, privacy.html, terms.html, accessibility.html   דפי המקור בעברית
en/, fr/                  דפים באנגלית ובצרפתית (נבנים אוטומטית, לא לערוך ידנית)
assets/
  css/, js/               עיצוב והתנהגות האתר
  img/projects/<slug>/    תמונות לכל פרויקט (24 פרויקטים)
  img/team/  img/press/  img/club/   צוות, כתבות, מועדון ה־VIP
  video/                  סרטוני האתר וכתוביות
  press/                  כתבות ב־PDF
  vendor/                 ספריות צד שלישי למפת הטיסות
marketing/                חומרים שיווקיים מחוץ לאתר (סרט המועדון)
tools/                    בניית התרגומים, הדפים המשפטיים ובדיקות האתר
docs/
  wiki/                   ויקי הפרויקט: העדפות, משימות פתוחות, אחסון ומוסכמות
  research/               מחקרים
  policies/               נהלים פנימיים (שימוש בתמונות AI)
  agents/                 הגדרות לסוכני Claude
.claude/                  הגדרות Claude Code: סקילים, סוכנים וכללים אוטומטיים
DESIGN.md, PRODUCT.md     מערכת העיצוב והגדרת המוצר
render.yaml               הגדרות האחסון ב־Render
```

## אחסון והעלאה לאוויר

האתר הוא אתר סטטי (HTML, CSS ו־JS, בלי שלב build) שמתארח ב־Render. ההעלאה נעשית מהענף `main`. ההגדרות נמצאות ב־[render.yaml](render.yaml) והפרטים ב־[hosting-and-domain](docs/wiki/hosting-and-domain.md).

## הכלים של Claude בפרויקט

| מה | איפה | כמה |
|---|---|---|
| סקילים (כישורים מוכנים) | `.claude/skills/` | 76: מסמכים ו־PDF, עיצוב, שיווק ורשתות בישראל, ווטסאפ וטלגרם לעסקים, ועוד. רישיונות ב־[THIRD_PARTY_NOTICES](.claude/skills/THIRD_PARTY_NOTICES.md) |
| סוכנים מומחים | `.claude/agents/` | 288, עם [אינדקס בעברית](docs/agents/the-agency-roster.he.md) |
| תוספים (plugins) | `.claude/settings.json` | 44 חבילות, כולל SEO |
| מקורות נתונים ישראליים | `.mcp.json` | data.gov.il, שערי בנק ישראל, הלמ״ס. Claude מבקש אישור בשימוש הראשון |
| כללים אוטומטיים | `.claude/hooks/` | חסימת עריכה של דפים מתורגמים, בניית תרגום אוטומטית, בדיקת עיצוב |
| חוקת הפרויקט | `.specify/memory/constitution.md` | 5 העקרונות שכל שינוי חייב לעמוד בהם |

## למפתחים ול־Claude

הפקודות הרלוונטיות, מתוך תיקיית הפרויקט:

| פעולה | פקודה |
|---|---|
| בניית הדפים באנגלית ובצרפתית | `python3 tools/build_i18n.py && python3 tools/build_legal.py` |
| בדיקת תמונות וסרטונים | `python3 tools/check_images.py` |
| בדיקת דפדפן ונגישות בכל השפות | `node tools/site_check.mjs` |

המוסכמות המלאות נמצאות ב־[site-conventions](docs/wiki/site-conventions.md), ומערכת העיצוב ב־[DESIGN.md](DESIGN.md).
