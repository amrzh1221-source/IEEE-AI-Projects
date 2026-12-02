# Student Expense Tracker — الشرح الكامل (عربي) + أسئلة الدكتور

## 1) شرح الملفات والدوال (بالعربي)

### database.py — ملف قاعدة البيانات
مسؤول عن الاتصال بقاعدة بيانات SQLite وإنشاء الجدول.
- `DB_NAME`: اسم ملف قاعدة البيانات (`expenses.db`) ويتم إنشاؤه تلقائياً بجانب الكود.
- `connect_database()`: تفتح اتصالاً بقاعدة البيانات (وتنشئ الملف لو مش موجود).
- `create_table()`: تنفذ `CREATE TABLE IF NOT EXISTS` لإنشاء جدول `transactions` لو لم يكن موجوداً. الجدول فيه: `id, title, amount, category, type, date`. وفيه قواعد `CHECK` تمنع المبلغ السالب ونوعاً غير Income/Expense.

### expense_tracker.py — الكلاس الرئيسي `ExpenseTracker`
- `__init__(self, db_name)`: الكونستركتور؛ يحفظ اسم الملف وينشئ الجدول.
- دوال التحقق (ترفع `ValueError` عند الخطأ):
  - `check_amount()`: المبلغ لازم يكون رقماً أكبر من صفر.
  - `check_type()`: النوع لازم يكون Income أو Expense.
  - `check_date()`: التاريخ لازم يكون حقيقياً بصيغة `YYYY-MM-DD` (مثلاً 2026-02-30 مرفوض).
  - `check_text()`: النص (الوصف/التصنيف) لا يكون فارغاً.
- `add_transaction()`: تتحقق من البيانات ثم تعمل `INSERT` وتحفظ بـ `commit()` وترجع الـ ID الجديد.
- `get_all_transactions()`: `SELECT` لكل العمليات (الأحدث أولاً).
- `filter_by_category()`: عمليات تصنيف معين (`WHERE category = ?`).
- `filter_by_type()`: عمليات Income فقط أو Expense فقط.
- `update_amount()`: `UPDATE` لتعديل المبلغ بواسطة الـ ID، وترجع True لو الـ ID موجود.
- `update_category()`: `UPDATE` لتعديل التصنيف بواسطة الـ ID.
- `delete_transaction()`: `DELETE` لحذف عملية نهائياً بواسطة الـ ID.
- `get_summary()`: تحسب إجمالي الدخل، إجمالي المصروفات، الرصيد الصافي، وإجمالي الصرف لكل تصنيف (باستخدام `SUM` و `GROUP BY`).

### main.py — واجهة المستخدم (القائمة)
- `show_menu()`: تطبع القائمة الرئيسية.
- `print_table()`: تطبع العمليات في جدول منسق.
- `ask_text()`, `ask_amount()`, `ask_date()`, `ask_id()`: دوال تكرر السؤال حتى يدخل المستخدم قيمة صحيحة (فلا يتعطل البرنامج).
- `add_transaction()`: إضافة دخل أو مصروف.
- `view_all()`: عرض كل العمليات.
- `filter_transactions()`: الفلترة بالتصنيف أو بالنوع.
- `edit_transaction()`: تعديل المبلغ أو التصنيف.
- `delete_transaction()`: حذف مع سؤال تأكيد (y/n).
- `show_summary()`: عرض الملخص المالي.
- `main()`: الحلقة الرئيسية؛ بعد كل عملية يضغط المستخدم Enter ويرجع للقائمة.

### README.md و requirements.txt
- `README.md`: شرح المشروع بالإنجليزي.
- `requirements.txt`: فارغ فعلياً لأن المشروع لا يحتاج مكتبات خارجية (sqlite3 مدمجة في بايثون).

### test_tracker.py (ملف إضافي)
يختبر كل الحالات تلقائياً على قاعدة بيانات مؤقتة لا تمس بياناتك.

---

## 2) طريقة التشغيل في Visual Studio Code
1. ثبّت Python 3 من python.org (فعّل خيار Add Python to PATH).
2. افتح VS Code ← **File → Open Folder** ← اختر مجلد `Student-Expense-Tracker`.
3. افتح الـ Terminal: **Terminal → New Terminal**.
4. شغّل البرنامج:
   ```
   python main.py
   ```
   (أو `python3 main.py` على Mac/Linux).
5. لتشغيل الاختبارات: `python test_tracker.py`.

---

## 3) مثال على المخرجات (من تشغيل حقيقي)

**قاعدة بيانات فارغة:**
```
--- All Transactions ---

No transactions found.
```

**عرض كل العمليات:**
```
----------------------------------------------------------------------
ID   Date        Title               Category    Type         Amount
----------------------------------------------------------------------
3    2026-12-02  Bus ticket          Transport   Expense       20.00
2    2026-12-01  Lunch               Food        Expense       45.50
1    2026-12-01  Monthly allowance   Allowance   Income      1500.00
----------------------------------------------------------------------
Total records: 3
```

**إدخال خاطئ (لا يتعطل البرنامج):**
```
Amount: abc
Error: please enter a number (example: 25.50).
Amount: -5
Error: amount must be greater than zero.
Date (YYYY-MM-DD) [Enter = 2026-12-02]: 2026-13-45
Error: Date must be a real date in format YYYY-MM-DD.
```

**الملخص المالي (بعد التعديل والحذف):**
```
--- Financial Summary ---
Total Income   : 1500.00
Total Expenses : 50.00
Net Balance    : 1450.00

Spending per category:
  Food                50.00
```

---

## 4) نتائج الاختبار
تم اختبار كل السيناريوهات المطلوبة، ونجحت كلها (`All tests passed!`):

| السيناريو | النتيجة |
|---|---|
| إضافة دخل | ✅ |
| إضافة مصروفات | ✅ |
| عرض كل العمليات | ✅ |
| الفلترة بالتصنيف | ✅ |
| الفلترة بالنوع | ✅ |
| تعديل المبلغ | ✅ |
| تعديل التصنيف | ✅ |
| حذف عملية | ✅ |
| الملخص المالي | ✅ |
| إدخالات غير صحيحة (مبلغ سالب/صفر/نص، تاريخ خاطئ، نوع خاطئ، نص فارغ، ID غير موجود) | ✅ |
| قاعدة بيانات فارغة | ✅ |

كما جُرّبت القائمة كاملة عبر `main.py` (بما في ذلك خيار غير صحيح في القائمة، وإلغاء الحذف).

## 5) مراجعة نهائية (Bugs / نقاط ناقصة)
- كل المتطلبات مغطاة: الإضافة، العرض، الفلترة، التعديل، الحذف، الملخص.
- لم يُكتشف أي خطأ أثناء الاختبار.
- ملاحظة: التصنيفات تُحفظ بصيغة `Title Case` (food ← Food) حتى تعمل الفلترة بدون حساسية لحالة الأحرف.
- ملاحظة: "الصرف لكل تصنيف" يحسب المصروفات (Expense) فقط، والدخل لا يدخل فيه.
- تحسين اختياري مستقبلاً: تعديل الوصف والتاريخ (غير مطلوب في الواجب).

---

## 6) Possible Professor Questions (Simple English Answers)

**1. Why did you use SQLite?**
It is built into Python, needs no installation or server, and stores data in a single file. It is perfect for a small student project.

**2. What is a parameterized query? Why use `?`?**
It sends the SQL command and the values separately. The `?` is a placeholder filled safely by sqlite3. It prevents SQL injection, where a user types SQL code to damage the database.

**3. What is SQL injection? How did you prevent it?**
It is an attack where input text becomes part of the SQL command. I never join user text into the query; I always pass values as parameters. My test file even stores `x'); DROP TABLE transactions;--` safely as plain text.

**4. Why do you call `commit()`?**
INSERT, UPDATE and DELETE are only temporary until `commit()` saves them permanently to the file.

**5. Why do you close the connection?**
To free resources and avoid locked files or leaks. Every method opens a connection, does its work, and closes it.

**6. What is `__init__` and `self`?**
`__init__` is the constructor; it runs automatically when I create an object (`ExpenseTracker()`). `self` refers to the current object, so methods can use its data like `self.db_name`.

**7. Where is OOP used in your project?**
The `ExpenseTracker` class groups all database operations as methods. In `main.py` I create one object (`tracker = ExpenseTracker()`) and call its methods.

**8. Why separate the code into three files?**
Separation of concerns: `database.py` handles the database, `expense_tracker.py` handles business logic, and `main.py` handles user interaction. It is easier to read, test and change.

**9. How do you validate the amount?**
`check_amount()` converts the input to a number and rejects text, zero and negative values. The database also has `CHECK (amount > 0)` as a second safety layer.

**10. How do you validate the date?**
`datetime.strptime(text, "%Y-%m-%d")` accepts only real dates in that format. So `2026-02-30` is rejected.

**11. What does `CREATE TABLE IF NOT EXISTS` do?**
It creates the table only if it is missing, so the program can run many times without errors or losing data.

**12. What is `PRIMARY KEY AUTOINCREMENT`?**
It gives every transaction a unique ID that increases automatically, so I can edit or delete by ID.

**13. How does the program avoid crashing on bad input?**
Input functions loop until the value is valid, the class raises `ValueError` for bad data which `main.py` catches with `try/except`, and Ctrl+C is handled.

**14. How is the net balance calculated?**
Net balance = total income − total expenses. Totals come from SQL `SUM(amount)` filtered by type.

**15. How is spending per category calculated?**
With `SELECT category, SUM(amount) ... WHERE type = 'Expense' GROUP BY category`.

**16. What does `COALESCE(SUM(amount), 0)` do?**
When the table is empty, `SUM` returns `NULL`. `COALESCE` replaces it with 0, so an empty database shows 0.00 instead of an error.

**17. How do you know if an ID exists when editing or deleting?**
`cursor.rowcount` tells how many rows were changed. If it is 0, no transaction had that ID, and I show an error message.

**18. What does `fetchall()` return?**
A list of tuples; each tuple is one row, for example `(1, 'Lunch', 45.5, 'Food', 'Expense', '2026-12-01')`.

**19. How did you test the program?**
`test_tracker.py` uses a temporary database and `assert` statements to test every feature, invalid inputs and the empty database. I also ran the menu manually.

**20. How could you improve the project?**
Add editing for title and date, monthly reports, export to CSV, budget limits, or a graphical interface.
