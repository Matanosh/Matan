# Avalanche: עמוד אינסטגרם

ערכה מלאה לעמוד, בשפה העיצובית של קטלוג Black Series 2027. העיצוב והכיתובים אושרו על ידי הבעלים ב-2026-12-29. **עדיין לא פורסם דבר: אין חשבון לאוולנץ', ואישור לתזמון עצמו עוד לא ניתן.**

- `preview.html`: הדמיית העמוד. לחיצה על פוסט פותחת אותו עם הכיתוב.
- `posts/`: 12 פוסטים, 1080x1350. שניים מהם קרוסלות (09 ו-13), לפי סדר המספרים.
- `reels/`: שלושה רילס 1080x1920 ותמונת שער לכל אחד. הפסקול חובר כאן בקוד, ולכן אין צורך ברישיון.
- `profile/`: תמונת פרופיל ושש תמונות להדגשות.
- `src/posts.json`: כיתובים, האשטאגים וטקסט חלופי לכל פוסט, וגם הביו.

## סדר ההעלאה

מעלים מהסוף להתחלה: 15 ראשון, 01 אחרון. כך הרשת מסתדרת כמו בהדמיה, עם עמודה בהירה באמצע. בסוף נועצים את 01.

## הצעה להשקה בשלושה ימים

| יום | מעלים, לפי הסדר | מה רואים |
|---|---|---|
| 1 (רצוי 30.12) | 15, 14, 13, 12, 11, 10 | טיזר ומוצרים |
| 2 (רצוי 31.12) | 09, 08, 07, 06, 05, 04 | המדע, המניפסט ושני רילס |
| 3 (רצוי 1.1) | 03, 02, 01 | חשיפת המארז, מוצר הדגל וסרטון הפתיחה |

אם החשבון נפתח מאוחר יותר, מזיזים את שלושת הימים יחד. "New Year" מופיע בביו, בפוסט 03 וברילס 01, ולכן כדאי לעלות קרוב לתחילת ינואר.

## לפני פרסום

- הדמות והסצנות נראות כמו תוצר AI. אם כן, מסמנים "AI info" בהעלאה של כל פוסט שמופיעות בו.
- על אריזת האמפולות כתוב "Anti-Hair Loss" ו-"Activates follicles & reduces shedding" (פוסטים 11 ו-14). בארה"ב טענה כזו עלולה להפוך מוצר קוסמטי לתרופה. בכיתובים היא לא מופיעה. לבדוק עם יועץ רגולציה לפני קידום ממומן בחו"ל.
- שם המשתמש `avalanche.hairlab` הוא הצעה ולא נבדק.

## בנייה מחדש

    cd src
    node render.mjs
    python3 reels.py <masterclass.mp4>
    python3 preview.py

## Schedule approval

The owner approved `schedule.json` on 2026-12-29 ("מאשר את הלוח"): 15 items, 30.12 to 1.1, with the AI info label on 01, 04, 06, 07 and 13. It applies to the new Avalanche account only, never to `matansito` or `msgroupproject`. If the dates move, show the owner the new dates first.

**Route changed on 2026-12-29:** the owner chose to have someone in the office upload the items by hand from the upload pack, at the approved times. Nothing is scheduled through vidIQ. Do not schedule these items automatically, or they will be posted twice.
