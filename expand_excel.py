import pandas as pd
import itertools

# 1. قراءة الإكسل الحالي
df = pd.read_excel("knowledge_base.xlsx")

# 2. قاموس المرادفات (بيغير الكلمات ويجيب صيغ تانية)
synonyms = {
    "كيف": ["ازاي", "كيفن", "كيفو", "داير", "عايز", "اريد"],
    "جامعة أخرى": ["جامعة تانية", "جامعة خارجية", "جامعة تاني"],
    "أحول": ["انقل", "تحويل", "احول"],
    "أسجل": ["اسجل", "سجل", "تسجيل", "اقدم"],
    "الرسوم": ["مصاريف", "تكلفة", "سعر", "دفع", "فلوس", "قسط"],
    "ما": ["شنو", "ايه", "وش", "إيش"],
    "أين": ["وين", "فين"],
    "كلمة المرور": ["باسورد", "الرقم السري"]
}

new_rows = []

# 3. بنلف على كل سؤال موجود، وبنعمل منه نسخ
for index, row in df.iterrows():
    q = str(row['Question'])
    a = str(row['Answer'])
    c = str(row['Category'])
    
    # بنضيف السؤال الأصلي
    new_rows.append({"Question": q, "Answer": a, "Category": c})
    
    # بنشوف لو فيه كلمات من القاموس ونعمل منها نسخ
    for key, values in synonyms.items():
        if key in q:
            for val in values:
                new_q = q.replace(key, val)
                new_rows.append({"Question": new_q, "Answer": a, "Category": c})

# 4. نشيل أي تكرار
final_df = pd.DataFrame(new_rows).drop_duplicates(subset=['Question'])
final_df.insert(0, 'ID', range(1, 1 + len(final_df)))

# 5. نحفظ الملف
with pd.ExcelWriter("knowledge_base.xlsx", engine='openpyxl') as writer:
    final_df.to_excel(writer, sheet_name="الأسئلة والأجوبة", index=False)
    
    # تنسيق الأعمدة عشان تبان حلوة
    worksheet = writer.sheets["الأسئلة والأجوبة"]
    worksheet.column_dimensions['A'].width = 8
    worksheet.column_dimensions['B'].width = 40
    worksheet.column_dimensions['C'].width = 70
    worksheet.column_dimensions['D'].width = 30

print(f"✅ تم مضاعفة الأسئلة بنجاح! الملف بقى فيه {len(final_df)} سؤال.")