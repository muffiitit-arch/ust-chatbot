from flask import Flask, render_template, request, jsonify
import pandas as pd
from rapidfuzz import process, fuzz
import re
import csv
from datetime import datetime
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# تشغيل البرنامج
app = Flask(__name__)

# قراءة ملف الإكسل
try:
    file_path = os.path.join(BASE_DIR, "knowledge_base.xlsx")
    df = pd.read_excel(file_path)
    print("تم تحميل الأسئلة بنجاح")
except Exception as e:
    print("ملف الاكسل غير موجود أو هناك خطأ:", e)
    df = pd.DataFrame(columns=["ID", "Question", "Answer", "Category"])

# داله  توحيد  العربي الدارجي لي  عربي فصحه و جذف  التشكيل  
def normalize_arabic(text):
    text = str(text)
    words = {
        "ازاي": "كيف", "إزاي": "كيف", "ايه": "ما", "عايز": "اريد", 
        "عاوز": "اريد", "باسورد": "كلمة المرور", "وين": "اين", 
        "فين": "اين", "شنو": "ما", "إيش": "ما", "داير": "اريد", 
        "هاي": "مرحبا", "الرسوم": "رسوم", "أدفع": "دفع", "ادفع": "دفع", 
        "تدفع": "دفع", "الدفع": "دفع", "بفلوس": "رسوم", 
        "السعر": "رسوم", "التكلفة": "رسوم", "المصروفات": "رسوم", 
        "مصروفات": "رسوم", "تكلفة": "رسوم", "سعر": "رسوم",
        "تانية": "اخرى", "تانى": "اخرى", "اجنبى": "غير سوداني", "أجنبي": "غير سوداني"
    }
    for word, replacement in words.items():
        text = text.replace(word, replacement)
        
    text = re.sub(r'[إأآا]', 'ا', text)
    text = re.sub(r'ى', 'ي', text)
    text = re.sub(r'ة', 'ه', text)
    text = re.sub(r'[ًٌٍَُِّْ]', '', text)
    text = re.sub(r'[^\w\s]', '', text)
    return text.strip()

# داله الرد  على التحيات  
def get_general_response(text):
    text = normalize_arabic(text)
    if "السلام" in text or "مرحبا" in text or "اهلا" in text:
        return "وعليكم السلام ورحمة الله وبركاته، أهلاً بك!"
    if "شكرا" in text or "مشكور" in text:
        return "العفو، في خدمتك دائماً!"
    if "وداعا" in text or "باي" in text:
        return "في رعاية الله، نتمنى لك التوفيق!"
    return None

# دالة البحث عن السؤال
def search_answer(user_question, data_table):
    if len(data_table) == 0:
        return None
        
    clean_question = normalize_arabic(user_question)
    all_questions = data_table["Question"].apply(normalize_arabic).tolist()
    
    result = process.extractOne(clean_question, all_questions, scorer=fuzz.token_set_ratio)
    
    if result:
        best_match, score, index = result
        if score >= 80:
            return str(data_table.iloc[index]["Answer"])
    return None

#معالجت السوال  
def process_question(user_question, category):
    #  نشوف هل هي تحية أو شكر 
    greeting = get_general_response(user_question)
    if greeting:
        return greeting

    #  نشوف السؤال طويل ولا قصير
    clean_question = normalize_arabic(user_question)
    if len(clean_question) <= 3:
        return "ممكن توضح سؤالك أكتر؟"

    #  لو المستخدم في الرئيسية، يدور في كل الإكسل
    if category == "الرئيسية":
        answer = search_answer(user_question, df)
        if answer:
            return answer
        else:
            return "للأسف ما قادر ألاقي إجابة لسؤالك"
            
    # 4. لو المستخدم في قسم معين
    else:
        #  يدور في القسم اللي هو واقف فيه بس
        category_clean = str(category).strip()
        search_table = df[df['Category'].str.strip() == category_clean]
        
        if len(search_table) > 0:
            answer = search_answer(user_question, search_table)
            if answer:
                return answer
        
        #  لو غير موجود  في القسم ده، سشوف  في باقي الأقسام عشان يوجهه
        all_categories = df['Category'].unique()
        for other_section in all_categories:
            # نتخطى القسم اللي إحنا فيه
            if str(other_section).strip() == category_clean:
                continue
            
            other_table = df[df['Category'].str.strip() == str(other_section).strip()]
            other_answer = search_answer(user_question, other_table)
            
            if other_answer:
                return "السؤال ده في قسم " + str(other_section) + " يرجى الذهاب للحصول على إجابة دقيقة"

    # لو السؤال غير موجود     
    return "للأسف ما قادر ألاقي إجابة لسؤالك"

# المسارات
# صفحة تسجيل الدخول
@app.route("/")
def login_page():
    return render_template("index.html")

# صفحة الدردشة
@app.route("/chat")
def chat_page():
    return render_template("index.html")

# استقبال السؤال
@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    user_question = data.get("question", "")
    category = data.get("category", "الرئيسية")
    answer = process_question(user_question, category)
    return jsonify({"answer": answer})

# استقبال التقييم
@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.get_json()
    q = data.get("question")
    a = data.get("answer")
    c = data.get("category")
    r = data.get("rating")
    file_exists = True
    try:
        open("feedback.csv", "r")
    except:
        file_exists = False
    with open("feedback.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Date", "Category", "Question", "Answer", "Rating"])
        now_time = datetime.now().strftime("%Y-%m-%d %H:%M")
        writer.writerow([now_time, c, q, a, r])
    return jsonify({"status": "success"})

# تشغيل البرنامج
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)