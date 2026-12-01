import pandas as pd
import re

print("جاري قراءة الملف وإصلاحه...")

# بنقرا الملف من غير أي هيدر عشان نتجنب اللخبطة
df = pd.read_excel("knowledge_base.xlsx", header=None)

# هنعمل قائمة جديدة نرتب فيها كل حاجة
clean_data = []

# بنلف على كل الصفوف
for index, row in df.iterrows():
    # بنجمع كل الكلام اللي في الصف في نص واحد
    row_text = " ".join([str(x) for x in row.values if pd.notna(x)])
    
    # لو السطر فاضي، نتخطاه
    if not row_text.strip() or row_text == "nan":
        continue

    # بنحاول نفصل السؤال عن الجواب
    # أغلب السطور فيها علامة استفهام "؟"، فلو لقيناها بنفصل عندها
    if "؟" in row_text:
        parts = row_text.split("؟", 1)
        question = parts[0].strip() + "؟"
        answer = parts[1].strip()
    else:
        # لو مفيش علامة استفهام، ناخد أول كلمتين كسؤال والباقي كجواب
        words = row_text.split()
        question = " ".join(words[:3])
        answer = " ".join(words[3:])

    # نمسح كلمة "nan" لو ظهرت في النص
    answer = answer.replace("nan", "").strip()
    
    # نحدد التصنيف (Category) بناءً على الكلام
    category = "القبول والتقديم والدراسة" # الافتراضي
    if any(w in row_text for w in ["رسوم", "دفع", "سداد", "قسط", "مصاري", "تكلفة"]):
        category = "الرسوم والدفع"
    elif any(w in row_text for w in ["تحويل", "عنوان", "موقع", "دعم", "تواصل", "إيميل"]):
        category = "التحويل ومعلومات الجامعة"
    elif any(w in row_text for w in ["تسجيل", "أسجل", "بوابة", "حساب", "كلمة المرور", "استمارة"]):
        category = "التسجيل والخدمات الإلكترونية"

    # لو السؤال أو الجواب فاضيين، نتخطى السطر
    if question and answer and len(question) > 3 and len(answer) > 3:
        clean_data.append({
            "Question": question,
            "Answer": answer,
            "Category": category
        })

# نحول القائمة لجدول
clean_df = pd.DataFrame(clean_data)

# نضيف عمود ID
clean_df.insert(0, 'ID', range(1, 1 + len(clean_df)))

# نحفظ الملف من جديد بشكل نضيف جداً
with pd.ExcelWriter("knowledge_base.xlsx", engine='openpyxl') as writer:
    clean_df.to_excel(writer, sheet_name="الأسئلة والأجوبة", index=False)

print(f"✅ تم إصلاح {len(clean_df)} سؤال بنجاح! الملف بقى نضيف جداً.")