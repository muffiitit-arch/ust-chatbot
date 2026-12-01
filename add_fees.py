import pandas as pd

# 1. نقرأ الملف
df = pd.read_excel("knowledge_base.xlsx", header=1)

# 2. الأسئلة الجديدة اللي هنضيفها
new_questions = [
    {"ID": 221, "Question": "كم رسوم الطالب المصري؟", "Answer": "5,392 درهم إماراتي", "Category": "الرسوم والدفع"},
    {"ID": 222, "Question": "كم رسوم الطالب المصري في بكالوريوس تقنية المعلومات؟", "Answer": "5,392 درهم إماراتي", "Category": "الرسوم والدفع"},
    {"ID": 223, "Question": "كم رسوم الطالب غير السوداني (المصري والسعودي)؟", "Answer": "7,600 درهم إماراتي", "Category": "الرسوم والدفع"},
    {"ID": 224, "Question": "كم رسوم الطالب الأجنبي في السودان؟", "Answer": "8,710,000 جنيه سوداني (للماجستير) أو حسب القسم للبكالوريوس", "Category": "الرسوم والدفع"}
]

# 3. نضيفهم للجدول
for q in new_questions:
    # نتأكد إننا مش مضيفينه قبل كده
    if not ((df['Question'] == q['Question']).any()):
        df.loc[len(df)] = q

# 4. نحفظ الملف
df.to_excel("knowledge_base.xlsx", index=False, header=True, startrow=1, sheet_name="الأسئلة والأجوبة")
print("✅ تم إضافة أسئلة الرسوم الجديدة بنجاح!")