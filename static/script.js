// 1. بنجيب العناصر من الصفحة
const chat_area = document.getElementById("chatBox");
const text_input = document.getElementById("userInput");
const send_button = document.getElementById("sendBtn");
const clear_button = document.getElementById("clearBtn");
const category_buttons = document.querySelectorAll(".cat-btn");
const menu_button = document.getElementById("toggleSidebar");
const side_menu = document.getElementById("sidebar");
const dark_overlay = document.getElementById("sidebarOverlay");
const close_menu_button = document.getElementById("closeSidebarBtn");
const suggestions_container = document.getElementById("suggestionsBox");

// القسم الحالي اللي المستخدم واقف فيه
let active_section = "الرئيسية";

// 2. الأسئلة الجاهزة لكل قسم
const suggestions_list = {
    "الرئيسية": ["كيف أسجل؟", "كم الرسوم؟", "ما شروط القبول؟"],
    "التسجيل والخدمات الإلكترونية": ["كيف أسجل؟", "المستندات المطلوبة للتسجيل", "كيف أستعيد كلمة المرور؟"],
    "القبول والتقديم والدراسة": ["ما شروط القبول العامة؟", "كم سنة بكالوريوس علوم الحاسوب؟", "ما هي أقسام كلية الحاسوب؟"],
    "الرسوم والدفع": ["كم رسوم كلية الحاسوب؟", "هل يمكن تقسيط الرسوم؟", "كيف أدفع رسوم التسجيل؟"],
    "التحويل ومعلومات الجامعة": ["كيف أحوّل من جامعة أخرى إلى UST؟", "ما هو موقع الجامعة؟", "أين مكتب القبول؟"]
};

// 3. دالة بتعرض الأسئلة الجاهزة
function change_suggestions(section_name) {
    if(!suggestions_container) return;
    suggestions_container.innerHTML = ""; // تفريغ المربع
    
    if (suggestions_list[section_name]) {
        suggestions_list[section_name].forEach(function(question_text) {
            let new_button = document.createElement("button");
            new_button.classList.add("suggest-btn");
            new_button.innerText = question_text;
            
            // لما ندوس على الزرار، نكتب السؤال ونبعته
            new_button.onclick = function() {
                text_input.value = question_text;
                ask_bot();
            };
            suggestions_container.appendChild(new_button);
        });
    }
}

// 4. دالة قفل القائمة الجانبية
function hide_menu() {
    side_menu.classList.remove("open");
    if (dark_overlay) dark_overlay.classList.remove("active");
}

// 5. فتح وقفل القائمة
if (menu_button) {
    menu_button.addEventListener("click", function() {
        if (window.innerWidth <= 768) {
            side_menu.classList.toggle("open");
            if (dark_overlay) dark_overlay.classList.toggle("active");
        } else {
            side_menu.classList.toggle("hidden");
        }
    });
}

if (close_menu_button) close_menu_button.addEventListener("click", hide_menu);
if (dark_overlay) dark_overlay.addEventListener("click", hide_menu);

// 6. تغيير القسم
category_buttons.forEach(function(button) {
    button.addEventListener("click", function() {
        category_buttons.forEach(function(b) { b.classList.remove("active"); });
        this.classList.add("active");
        
        active_section = this.getAttribute("data-cat");
        
        change_suggestions(active_section);

        // التعديل: لو القسم مش الرئيسية، نعرض رسالة الانتقال
        if (active_section !== "الرئيسية") {
            let sys_message = document.createElement("div");
            sys_message.classList.add("message", "system-message");
            sys_message.innerHTML = "<div class='bubble'><p>لقد انتقلت إلى قسم: <strong>" + active_section + "</strong></p></div>";
            chat_area.appendChild(sys_message);
            chat_area.scrollTop = chat_area.scrollHeight;
        }
        
        if (window.innerWidth <= 768) hide_menu();
    });
});

// 7. دالة تلوين الروابط
function make_links_clickable(text) {
    let temp_div = document.createElement("div");
    temp_div.textContent = text;
    let safe_text = temp_div.innerHTML;
    
    safe_text = safe_text.replace(/&lt;br&gt;/g, '<br>')
                         .replace(/&lt;strong&gt;/g, '<strong>')
                         .replace(/&lt;\/strong&gt;/g, '</strong>');

    const link_pattern = /((https?:\/\/)?(www\.)?[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}([^\s]*))/g;
    return safe_text.replace(link_pattern, function(match) {
        let url = match;
        if (!url.startsWith('http')) url = 'http://' + url;
        return "<a href='" + url + "' target='_blank'>" + match + "</a>";
    });
}

// 8. دالة مؤشر "يكتب..."
function show_loading() {
    let loading_box = document.createElement("div");
    loading_box.classList.add("message", "bot-message");
    loading_box.id = "typing-indicator";
    
    let avatar = document.createElement("img");
    avatar.src = "/static/images/logo.png";
    avatar.classList.add("chat-bot-avatar");
    
    let content_box = document.createElement("div");
    content_box.classList.add("message-content");
    
    let bubble = document.createElement("div");
    bubble.classList.add("bubble");
    bubble.innerHTML = "<p>يكتب...</p>";
    
    content_box.appendChild(bubble);
    loading_box.appendChild(avatar);
    loading_box.appendChild(content_box);
    chat_area.appendChild(loading_box);
    chat_area.scrollTop = chat_area.scrollHeight;
}

function hide_loading() {
    let loading = document.getElementById("typing-indicator");
    if (loading) loading.remove();
}

// 9. دالة إضافة الرسائل في الشات
function add_chat_message(text, sender, msg_id, original_q) {
    let wrapper = document.createElement("div");
    wrapper.classList.add("message", sender === "user" ? "user-message" : "bot-message");
    
    if (sender === "bot") {
        let avatar = document.createElement("img");
        avatar.src = "/static/images/logo.png";
        avatar.classList.add("chat-bot-avatar");
        wrapper.appendChild(avatar);
    }

    let content_box = document.createElement("div");
    content_box.classList.add("message-content");
    
    let bubble = document.createElement("div");
    bubble.classList.add("bubble");
    
    if (sender === "bot") {
        bubble.innerHTML = "<p>" + make_links_clickable(text) + "</p>";
    } else {
        let p = document.createElement("p");
        p.textContent = text;
        bubble.appendChild(p);
    }
    content_box.appendChild(bubble);
    
    // إضافة أزرار التقييم
    if (sender === "bot" && msg_id) {
        let feedback_box = document.createElement("div");
        feedback_box.classList.add("feedback-btns");
        feedback_box.dataset.question = original_q;
        feedback_box.dataset.answer = text;
        feedback_box.dataset.category = active_section;
        
        feedback_box.innerHTML = "<button onclick='save_feedback(\"up\", " + msg_id + ", this)'>👍</button>" +
                                 "<button onclick='save_feedback(\"down\", " + msg_id + ", this)'>👎</button>";
        content_box.appendChild(feedback_box);
    }
    
    wrapper.appendChild(content_box);
    chat_area.appendChild(wrapper);
    chat_area.scrollTop = chat_area.scrollHeight;
}

// 10. دالة حفظ التقييم
function save_feedback(rating, msg_id, clicked_button) {
    let parent_box = clicked_button.parentElement;
    if (parent_box.classList.contains("rated")) return; 
    parent_box.classList.add("rated");

    if (rating === "up") clicked_button.classList.add("rated-up");
    else clicked_button.classList.add("rated-down");

    let q = parent_box.dataset.question;
    let a = parent_box.dataset.answer;
    let c = parent_box.dataset.category;

    fetch("/feedback", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: q, answer: a, category: c, rating: rating })
    });

    if (rating === "down") {
        let thank_msg = document.createElement("div");
        thank_msg.classList.add("thank-you-msg");
        thank_msg.textContent = "شكراً لتقييمك، سنعمل على تحسين الإجابة.";
        parent_box.parentElement.appendChild(thank_msg); 
    }
}

// 11. دالة إرسال السؤال
function ask_bot() {
    let user_text = text_input.value.trim();
    if (user_text === "") return;

    add_chat_message(user_text, "user");
    text_input.value = "";
    show_loading();

    fetch("/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: user_text, category: active_section })
    })
    .then(response => response.json())
    .then(data => {
        setTimeout(function() {
            hide_loading();
            let new_msg_id = Date.now();
            add_chat_message(data.answer, "bot", new_msg_id, user_text);
        }, 700);
    });
}

// 12. زرار مسح الشات
if (clear_button) {
    clear_button.addEventListener("click", function () {
        chat_area.innerHTML = "<div class='message bot-message'><img src='/static/images/logo.png' class='chat-bot-avatar'><div class='message-content'><div class='bubble'><p>السلام عليكم ورحمة الله<br>أنا مساعد تسجيل، اكتب استفسارك وسأحاول مساعدتك</p></div></div></div>";
        change_suggestions(active_section);
    });
}

// 13. تشغيل الأزرار
send_button.addEventListener("click", ask_bot);
text_input.addEventListener("keydown", function(event) {
    if (event.key === "Enter") ask_bot();
});

// 14. تشغيل الاقتراحات أول ما الصفحة تفتح
change_suggestions(active_section);