import pandas as pd

# البيانات الأصلية اللي كانت في ملفك (نضيفة ومرتبة)
data = [
    {"Question": "كيف أسجل؟", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف أسجل في الكلية؟", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف أسجل في الجامعة؟", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف أتسجل؟", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف اسجل؟", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "وين أسجل؟", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "فين أسجل؟", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "اريد اسجل", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "عايز اسجل", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "داير اسجل", "Answer": "التسجيل يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف أقدم؟", "Answer": "التقديم يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "القبول والتقديم والدراسة"},
    {"Question": "كيف أقدم على الجامعة؟", "Answer": "التقديم يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "القبول والتقديم والدراسة"},
    {"Question": "كيف أقدم في الكلية؟", "Answer": "التقديم يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "القبول والتقديم والدراسة"},
    {"Question": "كيف اقدم؟", "Answer": "التقديم يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "القبول والتقديم والدراسة"},
    {"Question": "وين أقدم؟", "Answer": "التقديم يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "القبول والتقديم والدراسة"},
    {"Question": "فين أقدم؟", "Answer": "التقديم يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "القبول والتقديم والدراسة"},
    {"Question": "اريد اقدم", "Answer": "التقديم يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "القبول والتقديم والدراسة"},
    {"Question": "عايز اقدم", "Answer": "التقديم يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "القبول والتقديم والدراسة"},
    {"Question": "داير اقدم", "Answer": "التقديم يتم إلكترونياً عبر الرابط: https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "القبول والتقديم والدراسة"},
    {"Question": "ما هو موقع التسجيل للطلاب الجدد؟", "Answer": "https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "ما رابط التسجيل للطلاب الجدد؟", "Answer": "https://reg.ust.edu.sd/ar_SY/student/submit/new_internal", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "هل التسجيل إلكتروني أم حضوري؟", "Answer": "التسجيل يتم إلكترونياً عبر موقع الجامعة الرسمي", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف أكمل إجراءات التسجيل؟", "Answer": "ملء 4 خطوات: المعلومات الأساسية، أولياء الأمور، القبول، الأكاديمية، ثم التحقق من الهاتف والبريد الإلكتروني", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "ما الخطوة الأولى في التسجيل؟", "Answer": "كتابة الاسم الكامل بالعربي والإنجليزي، مع صورة شخصية، ورقم الهاتف، والبريد الإلكتروني، وعنوان المنزل", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "ما الخطوة الثانية في التسجيل؟", "Answer": "إدخال معلومات أولياء الأمور", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "ما الخطوة الثالثة في التسجيل؟", "Answer": "اختيار معايير الترشيح للقبول: عن طريق مكتب وزارة التعليم العالي، أو عن طريق الجامعة", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "ما الخطوة الرابعة في التسجيل؟", "Answer": "إدخال المعلومات الأكاديمية: رقم الجلوس، اسم المدرسة، المسار المختار، إرفاق نسخة من شهادة الثانوية", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "ما الذي يحدث بعد إرسال الاستمارة؟", "Answer": "يُرسل رمز تحقق من 4 أرقام على الهاتف، ورسالة على البريد الإلكتروني", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف أعرف تم تسجيلي؟", "Answer": "بعد إتمام التسجيل، يصل رمز تحقق من 4 أرقام على الهاتف، ورسالة تأكيد على البريد الإلكتروني", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "ماذا يحدث بعد التسجيل؟", "Answer": "يُنشئ النظام حساباً للطالب باستخدام البريد الإلكتروني المُقدَّم، ويُرسل رابطاً لإنشاء كلمة مرور جديدة", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف أدخل نظام التسجيل؟", "Answer": "باستخدام البريد الإلكتروني وكلمة المرور", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف أستعيد كلمة المرور؟", "Answer": "من خلال نظام استعادة كلمة المرور على البوابة الرقمية", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "كيف يستعيد الطالب كلمة المرور؟", "Answer": "يختار طالب، ثم يملأ الاستمارة: الاسم الرباعي، الكلية، عام الدخول، الإيميل الشخصي", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "ما شروط القبول العامة في الجامعة؟", "Answer": "استيفاء شروط القبول العامة التي يقرها المجلس القومي للتعليم العالي والبحث العلمي", "Category": "القبول والتقديم والدراسة"},
    {"Question": "هل هناك اختبار للقبول؟", "Answer": "اجتياز اختبار أو معاينة شخصية وفق ما تحدده الكلية", "Category": "القبول والتقديم والدراسة"},
    {"Question": "ما الشروط الأساسية للقبول في كلية الحاسوب؟", "Answer": "الحصول على الشهادة السودانية أو ما يعادلها، النجاح في المواد المؤهلة، اجتياز اختبارات القبول والمعاينة، موافقة الوزارة", "Category": "القبول والتقديم والدراسة"},
    {"Question": "ما هي أقسام كلية علوم الحاسوب وتقانة المعلومات؟", "Answer": "علوم الحاسوب (تخصص الذكاء الاصطناعي وعلم البيانات)، تقنية المعلومات، تكنولوجيا المعلومات والاتصالات، نظم المعلومات، الدبلوم في تقنية المعلومات", "Category": "القبول والتقديم والدراسة"},
    {"Question": "كم سنة دبلوم تقنية المعلومات؟", "Answer": "3 سنوات", "Category": "القبول والتقديم والدراسة"},
    {"Question": "كم سنة بكالوريوس علوم الحاسوب؟", "Answer": "4 سنوات", "Category": "القبول والتقديم والدراسة"},
    {"Question": "كم مدة البكالوريوس؟", "Answer": "4 سنوات", "Category": "القبول والتقديم والدراسة"},
    {"Question": "ما المستندات المطلوبة للتسجيل؟", "Answer": "ملء طلب الالتحاق + أصل وصورة الشهادة السودانية + أصل وصورة الرقم الوطني + صورة شخصية", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "هل أحتاج صور شخصية؟", "Answer": "نعم، صورة واحدة بأبعاد لا تتجاوز 1024×1024، وبحجم أقل من 2 ميجابايت", "Category": "التسجيل والخدمات الإلكترونية"},
    {"Question": "ما شروط التحويل من جامعة أخرى إلى كلية الحاسوب في UST؟", "Answer": "التحويل من الكلية المحول منها إلى ما يناظرها في UST", "Category": "التحويل ومعلومات الجامعة"},
    {"Question": "كيف أحوّل إلى كلية أخرى داخل UST؟", "Answer": "عبر الرابط: reg.ust.edu.sd/ust/online/transfer", "Category": "التحويل ومعلومات الجامعة"},
    {"Question": "كيف أحوّل من جامعة أخرى إلى UST؟", "Answer": "عبر الرابط: reg.ust.edu.sd/student/submit/new_internal", "Category": "التحويل ومعلومات الجامعة"},
    {"Question": "ما شروط القبول للماجستير؟", "Answer": "الحصول على درجة البكالوريوس بمرتبة الشرف أو ما يعادلها في التخصص المعني من جامعة معترف بها", "Category": "القبول والتقديم والدراسة"},
    {"Question": "كم رسوم ماجستير أمن المعلومات (سوداني - السودان)؟", "Answer": "4,030,000 جنيه سوداني (إجمالي الرسوم)", "Category": "الرسوم والدفع"},
    {"Question": "كم رسوم ماجستير أمن المعلومات (أجنبي - السودان)؟", "Answer": "8,710,000 جنيه سوداني (إجمالي الرسوم)", "Category": "الرسوم والدفع"},
    {"Question": "كم رسوم قسم بكالوريوس تقنية المعلومات (سوداني - أمدرمان)؟", "Answer": "2,650,000 جنيه سوداني", "Category": "الرسوم والدفع"},
    {"Question": "كم رسوم قسم علوم الحاسوب (سوداني - أمدرمان)؟", "Answer": "2,450,000 جنيه سوداني", "Category": "الرسوم والدفع"},
    {"Question": "كم رسوم كلية الحاسوب؟", "Answer": "تختلف حسب القسم والفئة: من 2,350,000 إلى 2,650,000 جنيه سوداني (سوداني - أمدرمان)، أو 5,392 درهم (سوداني - مصر والسعودية)، أو 7,600 درهم (غير سوداني - مصر والسعودية)", "Category": "الرسوم والدفع"},
    {"Question": "هل توجد رسوم للتسجيل؟", "Answer": "نعم، رسوم الترشيح + رسوم تقديم الطلب", "Category": "الرسوم والدفع"},
    {"Question": "كيف أدفع رسوم التسجيل؟", "Answer": "الدفع يتم عبر بطاقة الصراف الآلي (ATM)", "Category": "الرسوم والدفع"},
    {"Question": "هل يمكن تقسيط الرسوم؟", "Answer": "نعم، يمكن الدفع الكامل، أو على قسطين، أو ثلاث دفعات، كلها عبر بطاقة الصراف الآلي (ATM)", "Category": "الرسوم والدفع"},
    {"Question": "ما هي البوابة الرقمية للطالب؟", "Answer": "الرابط: https://ustgate.ust.edu.sd/sup/", "Category": "التحويل ومعلومات الجامعة"},
    {"Question": "مع من أتواصل عند حدوث مشكلة؟", "Answer": "الدعم الفني عبر: http://support.ust.edu.sd", "Category": "التحويل ومعلومات الجامعة"},
    {"Question": "أين مكتب القبول؟", "Answer": "مكتب القبول، مجمع العلوم الإدارية، أم درمان", "Category": "القبول والتقديم والدراسة"},
    {"Question": "ما هو موقع الجامعة", "Answer": "https://www.ust.edu.sd/", "Category": "التحويل ومعلومات الجامعة"},
    {"Question": "السلام عليكم", "Answer": "وعليكم السلام ورحمة الله وبركاته، كيف يمكنني مساعدتك", "Category": "القبول والتقديم والدراسة"},
    {"Question": "مرحبا", "Answer": "أهلاً وسهلاً بك، كيف يمكنني مساعدتك", "Category": "القبول والتقديم والدراسة"},
    {"Question": "شكرا", "Answer": "العفو، في خدمتك دائماً", "Category": "القبول والتقديم والدراسة"}
]

# تحويل البيانات لجدول
df = pd.DataFrame(data)

# إضافة عمود ID في الأول
df.insert(0, 'ID', range(1, 1 + len(df)))

# حفظ الملف مع تنسيقات الألوان وتوسيع الأعمدة
with pd.ExcelWriter("knowledge_base.xlsx", engine='openpyxl') as writer:
    df.to_excel(writer, sheet_name="الأسئلة والأجوبة", index=False)
    
    # التنسيق
    worksheet = writer.sheets["الأسئلة والأجوبة"]
    
    # 1. تلوين وتوسيع الهيدر
    from openpyxl.styles import PatternFill, Font, Alignment
    
    header_fill = PatternFill(start_color="1f2a5c", end_color="1f2a5c", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)
    
    for col in range(1, 5):
        cell = worksheet.cell(row=1, column=col)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    # 2. توسيع الأعمدة عشان الكلام يبان
    worksheet.column_dimensions['A'].width = 8   # ID
    worksheet.column_dimensions['B'].width = 40  # Question
    worksheet.column_dimensions['C'].width = 70  # Answer
    worksheet.column_dimensions['D'].width = 30  # Category

print("✅ تم إنشاء ملف knowledge_base.xlsx جديد ونضيف بألوان وتنسيق ممتاز!")