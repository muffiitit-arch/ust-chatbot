import pandas as pd

# 1. نقرأ ملف الإكسل
df = pd.read_excel("knowledge_base.xlsx", header=1)

# 2. دالة بتقرر القسم الصح لكل سؤال
def get_correct_category(row):
    q = str(row['Question']).strip()
    current_cat = str(row['Category']).strip()
    
    # لو السؤال فيه كلمات عن الرسوم والدفع
    if any(w in q for w in ["رسوم", "دفع", "سداد", "قسط", "ATM", "تكلفة", "مصاريف"]):
        return "الرسوم والدفع"
    
    # لو السؤال فيه كلمات عن التحويل ومعلومات الجامعة
    elif any(w in q for w in ["تحويل", "موقع الجامعة", "عنوان", "تواصل", "رقم", "إيميل", "دعم"]):
        return "التحويل ومعلومات الجامعة"
    
    # لو السؤال فيه كلمات عن التسجيل والخدمات
    elif any(w in q for w in ["تسجيل", "دخول", "بوابة", "كلمة المرور", "حساب", "استعادة", "أسجل", "أقدم"]):
        return "التسجيل والخدمات الإلكترونية"
    
    # أي حاجة تانية تفضل في القبول والدراسة
    else:
        return "القبول والتقديم والدراسة"

# 3. نطبق التصحيح على كل الصفوف
df['Category'] = df.apply(get_correct_category, axis=1)

# 4. نحفظ الملف من جديد
df.to_excel("knowledge_base.xlsx", index=False, header=True, startrow=1, sheet_name="الأسئلة والأجوبة")

print("✅ تم تصحيح الأقسام بنجاح! افتح الملف وشوف الفرق.")