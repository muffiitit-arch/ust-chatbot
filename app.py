from flask import Flask, render_template, request, jsonify
import pandas as pd
from rapidfuzz import process, fuzz
import re
import os
import csv
from datetime import datetime

app = Flask(__name__)

# 1. قراءة قاعدة المعرفة
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
try:
    df = pd.read_excel(os.path.join(BASE_DIR, "knowledge_base.xlsx"), header=0)
except Exception as e:
    print(f"خطأ في تحميل الملف: {e}")
    df = pd.DataFrame(columns=["ID", "Question", "Answer", "Category"])

# 2. دالة التنظيف والمرادفات
def normalize_arabic(text):
    text = str(text)
    synonyms = {
        "ازاي": "كيف", "إزاي": "كيف", "ايه": "ما", "عايز": "اريد", 
        "عاوز": "اريد", "باسورد": "كلمة المرور", "وين": "اين", 
        "فين": "اين", "شنو": "ما", "إيش": "ما", "داير": "اريد", 
        "هاي": "مرحبا",
        "الرسوم": "رسوم", "أدفع": "دفع", "ادفع": "دفع", 
        "تدفع": "دفع", "الدفع": "دفع", "بفلوس": "رسوم", 
        "السعر": "رسوم", "التكلفة": "رسوم", "المصروفات": "رسوم", 
        "مصروفات": "رسوم", "تكلفة": "رسوم", "سعر": "رسوم",
        "تانية": "اخرى", "تانى": "اخرى", "جامعة تانية": "جامعة اخرى",
        "اجنبى": "غير سوداني", "أجنبي": "غير سوداني"
    }
    for word, replacement in synonyms.items():
        text = text.replace(word, replacement)
    text = re.sub(r'[إأآا]', 'ا', text)
    text = re.sub(r'ى', 'ي', text)
    text = re.sub(r'ة', 'ه', text)
    text = re.sub(r'[ًٌٍَُِّْ]', '', text)
    text = re.sub(r'[^\w\s]', '', text)
    return text.strip()

# 3. دالة الردود العامة
def get_general_response(user_question):
    q = normalize_arabic(user_question)
    
    if any(w in q for w in ["السلام عليكم", "سلام", "مرحبا", "اهلا", "هاي"]):
        return "وعليكم السلام ورحمة الله وبركاته، أهلاً بك! كيف يمكنني مساعدتك اليوم؟"
    if any(w in q for w in ["شكرا", "مشكور", "تسلم"]):
        return "العفو، في خدمتك دائماً! هل تحتاج مساعدة أخرى؟"
    if any(w in q for w in ["مع السلامة", "وداعا", "باي"]):
        return "في رعاية الله، نتمنى لك التوفيق!"
    return None

# 4. دالة البحث الأساسية
def find_single_answer(user_q, filtered_df):
    if len(filtered_df) == 0:
        return None
    
    temp_df = filtered_df.reset_index(drop=True)
    questions = temp_df["Question"].apply(normalize_arabic).tolist()
    
    match = process.extractOne(user_q, questions, scorer=fuzz.token_set_ratio)
    
    if match:
        matched_question, score, index = match
        if score >= 80:
            return str(temp_df.iloc[index]["Answer"])
    return None

# 5. دالة تقسيم الأسئلة
def split_question(text):
    text = text.replace("وكم", "و كم").replace("وكيف", "و كيف")
    parts = re.split(r'[؟?\.!]+|\s+و\s+', text)
    final_parts = []
    for part in parts:
        part = part.strip()
        if len(part.split()) >= 2:
            final_parts.append(part)
    return final_parts

# 6. دالة معالجة السؤال
def get_answer(user_question, category):
    general_resp = get_general_response(user_question)
    if general_resp:
        return general_resp

    if category == "الرئيسية":
        filtered_df = df
    else:
        filtered_df = df[df['Category'] == category]
        if len(filtered_df) == 0:
            return "السؤال ده مش موجود في هذا القسم."

    user_q_norm = normalize_arabic(user_question)
    
    if len(user_q_norm.split()) <= 1:
        return "ممكن توضح سؤالك أكتر؟"

    parts = split_question(user_question)
    answers = []
    
    for part in parts:
        if "دفع" in part or "أدفع" in part:
            part = "كيف أدفع رسوم التسجيل" 
        elif "رسوم" in part and not any(w in part for w in ["ماجستير", "دبلوم", "بكالوريوس", "دكتوراة", "علوم الحاسوب", "تقنية المعلومات", "نظم المعلومات", "دفع"]):
            part = part.replace("رسوم", "رسوم كلية الحاسوب")
            
        part_norm = normalize_arabic(part)
        if len(part_norm.split()) < 2:
            continue
            
        ans = find_single_answer(part_norm, filtered_df)
        
        if not ans:
            clean_part = re.sub(r'\b(كيف|ما|هل|متى|أين|لماذا|ايه|شنو|وين|فين)\b', '', part_norm).strip()
            if len(clean_part.split()) >= 1:
                ans = find_single_answer(clean_part, filtered_df)

        if ans and ans not in answers:
            answers.append(ans)
    
    if answers:
        return "\n\n".join(answers)
    
    ans = find_single_answer(user_q_norm, filtered_df)
    if ans:
        return ans

    return "السؤال ده مش موجود في قاعدة المعرفة."

# --- المسارات ---
@app.route("/")
def login_page():
    return render_template("login.html")

@app.route("/chat")
def chat_page():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    data = request.get_json()
    user_question = data.get("question", "")
    category = data.get("category", "الرئيسية")
    answer = get_answer(user_question, category)
    return jsonify({"answer": answer})

@app.route("/feedback", methods=["POST"])
def feedback():
    data = request.get_json()
    q = data.get("question")
    a = data.get("answer")
    c = data.get("category")
    r = data.get("rating")
    
    feedback_file = os.path.join(BASE_DIR, "feedback.csv")
    file_exists = os.path.isfile(feedback_file)
    
    with open(feedback_file, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["Date", "Category", "Question", "Answer", "Rating"])
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), c, q, a, r])
        
    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)