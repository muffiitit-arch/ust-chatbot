import pandas as pd

try:
    df = pd.read_excel("knowledge_base.xlsx", header=1)
except Exception as e:
    print("مش لاقي الملف knowledge_base.xlsx، تأكد إنه في نفس الفولدر")
    exit()

if 'ID' not in df.columns:
    df.insert(0, 'ID', range(1, 1 + len(df)))

def assign_category(question):
    q = str(question)
    if any(word in q for word in ["رسوم", "دفع", "سداد", "قسط", "ATM", "تكلفة", "مصاريف"]):
        return "الرسوم والدفع"
    elif any(word in q for word in ["تحويل", "موقع الجامعة", "عنوان", "تواصل", "رقم", "إيميل", "دعم"]):
        return "التحويل ومعلومات الجامعة"
    elif any(word in q for word in ["تسجيل", "دخول", "بوابة", "كلمة المرور", "حساب", "استعادة"]):
        return "التسجيل والخدمات الإلكترونية"
    else:
        return "القبول والتقديم والدراسة"

df['Category'] = df['السؤال'].apply(assign_category)
df.rename(columns={'السؤال': 'Question', 'الجواب': 'Answer'}, inplace=True)
df.to_excel("knowledge_base.xlsx", index=False, header=True, startrow=1, sheet_name="الأسئلة والأجوبة")

print("تم تجهيز قاعدة البيانات وإضافة التصنيفات بنجاح! ")