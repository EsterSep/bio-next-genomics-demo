
# Bio Next Genomics — פרויקט דמו לסדנת הייטק

פרויקט קטן המציג **Frontend** ו-**Backend** עם תיעוד מלא, כדי לשמש בסיס לתרגולים עם Git/GitHub.
המטרה היא לאפשר לסטודנטים לבצע שינויים (פיצ'רים, באגים, בדיקות) ולדחוף Pull Requests.

---

## מה הפרויקט עושה?

- **Backend (FastAPI)**: מספק API קטן המדמה שירות ביואינפורמטי:
  - `/api/genes?q=...` — חיפוש בגנים מדוגמים (BRCA1, TP53 וכו').
  - `/api/analyze` — ניתוח רצף DNA: אחוז GC, Reverse-Complement, וחיפוש ORF ארוך ביותר (נאיבי).
  - `/api/jobs` (GET/POST) — יצירה ורשימה של "עבודות" ניתוח (לצורך תרגול מודל נתונים/סטטוסים).
- **Frontend (HTML/CSS/JS)**: ממשק דפדפן פשוט שמבצע קריאות ל-API, מציג תוצאות חיפוש וניתוח.

> כל הקוד מלווה בהערות כדי שיהיה נוח להרחיב ולהתאים במהלך הסדנה.

---

## איך מריצים?

### דרישות מוקדמות
- Python 3.9+ מותקן.
- אין צורך ב-Node.js — הפרונטאנד סטטי ומוגש ע"י `http.server`.

### הוראות ריצה מקומית

1) וירטואלית והתקנות:
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

2) הפעלת השרת (ברירת מחדל: `http://localhost:8000`):
```bash
uvicorn app:app --reload --port 8000
```

3) הפעלת הפרונטאנד (שרת סטטי בפורט 5173):
```bash
cd ../frontend
# פותח שרת סטטי מקומי
python -m http.server 5173
```

4) גלישה ליישום:
- פתחו בדפדפן: `http://localhost:5173`
- ודאו שה-API נגיש ב- `http://localhost:8000`
- ניתן לשנות כתובת API דרך הקונסול:
  ```js
  localStorage.setItem("api_base", "http://localhost:8000");
  ```

### בדיקות יחידה ל-Backend
```bash
cd backend
pytest
```

---

## מבנה תיקיות

```
bio-next-genomics-demo/
├─ backend/
│  ├─ app.py                # קוד FastAPI עם תיעוד מפורט
│  ├─ requirements.txt
│  ├─ data/
│  │  └─ mock_genes.json    # נתוני דמה לחיפוש גנים
│  └─ tests/
│     └─ test_app.py        # בדיקות לדוגמא (pytest)
└─ frontend/
   ├─ index.html
   ├─ style.css
   └─ script.js
```

---

## רעיונות לתרגילים/שינויים לסטודנטים

1. **Frontend**
   - הוסיפו הצגת טבלת ORFs עם צבעים/גרף.
   - טיפול בשגיאות נוח יותר (Toasts / banner).
   - החלפת שפת ממשק (i18n).
   - הוספת דפדוף/מיון לרשימת הגנים.

2. **Backend**
   - תמיכה ב-ORFs בשלושת המסגרות שלילי (Reverse Strand).
   - הוספת מסד נתונים אמיתי (SQLite) במקום זיכרון.
   - הוספת עמוד `GET /api/jobs/{id}` וסטטוס `running`.
   - קריאת קבצי FASTA (העלאה/ניתוח).

3. **DevOps**
   - הוספת Dockerfile ו-`docker-compose.yml`.
   - CI בעזרת GitHub Actions (בדיקות אוטומטיות).

4. **בדיקות**
   - כיסוי בדיקות לפונקציות העזר: `gc_content`, `reverse_complement`, `longest_orf`.

---

## זרימת עבודה עם Git/GitHub

1. **Fork** לריפו המרכזי (או יצירת ארגון "Bio Next Genomics").
2. **Clone** למחשב מקומי:
   ```bash
   git clone <URL של הריפו>
   ```
3. יצירת ענף חדש לכל משימה:
   ```bash
   git checkout -b feature/add-orf-table
   ```
4. ביצוע שינויים, הקפדה על הודעות קומיט ברורות:
   ```bash
   git add .
   git commit -m "feat(frontend): טבלת ORFs בסיסית"
   ```
5. **Push** ופתיחת **Pull Request**. וודאו שמתבצעות בדיקות אוטומטיות.
6. ביצוע Code Review הדדי, עד למיזוג.

---

## טיפים פדגוגיים

- שמרו על פיצ'רים קטנים עם דרישות ברורות.
- בקשו מהסטודנטים לכתוב Docstrings ולהוסיף הערות.
- עודדו שימוש ב-`Issues` ותיאוג עם `labels` (good first issue, bug, enhancement).

בהצלחה בסדנה!
