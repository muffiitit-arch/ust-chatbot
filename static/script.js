const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");
const sendBtn = document.getElementById("sendBtn");
const clearBtn = document.getElementById("clearBtn");
const catBtns = document.querySelectorAll(".cat-btn");
const toggleSidebar = document.getElementById("toggleSidebar");
const sidebar = document.getElementById("sidebar");
const sidebarOverlay = document.getElementById("sidebarOverlay");
const closeSidebarBtn = document.getElementById("closeSidebarBtn");
const suggestionsBox = document.getElementById("suggestionsBox");

const notice = document.getElementById("noticePopup");

if (localStorage.getItem("noticeShown") === "true") {
    notice.remove();
} else {
    localStorage.setItem("noticeShown", "true");

    setTimeout(() => {
        notice.classList.add("hide");

        setTimeout(() => {
            notice.remove();
        }, 400);
    }, 4000);
}
let currentCategory = "الرئيسية";

const suggestions = {
    "الرئيسية": ["كيف أسجل؟", "كم الرسوم؟", "ما شروط القبول؟"],
    "التسجيل والخدمات الإلكترونية": ["كيف أسجل؟", "المستندات المطلوبة للتسجيل", "كيف أستعيد كلمة المرور؟"],
    "القبول والتقديم والدراسة": ["ما شروط القبول العامة؟", "كم سنة بكالوريوس علوم الحاسوب؟", "ما هي أقسام كلية الحاسوب؟"],
    "الرسوم والدفع": ["كم رسوم كلية الحاسوب؟", "هل يمكن تقسيط الرسوم؟", "كيف أدفع رسوم التسجيل؟"],
    "التحويل ومعلومات الجامعة": ["كيف أحوّل من جامعة أخرى إلى UST؟", "ما هو موقع الجامعة؟", "أين مكتب القبول؟"]
};

function updateSuggestions(category) {
    if(!suggestionsBox) return;
    suggestionsBox.innerHTML = "";
    if (suggestions[category]) {
        suggestions[category].forEach(text => {
            const btn = document.createElement("button");
            btn.classList.add("suggest-btn");
            btn.innerText = text;
            btn.onclick = () => {
                userInput.value = text;
                sendQuestion();
            };
            suggestionsBox.appendChild(btn);
        });
    }
}

function closeMenu() {
    sidebar.classList.remove("open");
    if (sidebarOverlay) sidebarOverlay.classList.remove("active");
}

if (toggleSidebar) {
    toggleSidebar.addEventListener("click", function() {
        if (window.innerWidth <= 768) {
            sidebar.classList.toggle("open");
            if (sidebarOverlay) sidebarOverlay.classList.toggle("active");
        } else {
            sidebar.classList.toggle("hidden");
        }
    });
}

if (closeSidebarBtn) closeSidebarBtn.addEventListener("click", closeMenu);
if (sidebarOverlay) sidebarOverlay.addEventListener("click", closeMenu);

catBtns.forEach(btn => {
    btn.addEventListener("click", function() {
        catBtns.forEach(b => b.classList.remove("active"));
        this.classList.add("active");
        currentCategory = this.getAttribute("data-cat");
        
        updateSuggestions(currentCategory);

        const sysMsgWrapper = document.createElement("div");
        sysMsgWrapper.classList.add("message", "system-message");
        sysMsgWrapper.innerHTML = `
            <div class="bubble">
                <p>لقد انتقلت إلى قسم: <strong>${currentCategory}</strong></p>
            </div>
        `;
        chatBox.appendChild(sysMsgWrapper);
        chatBox.scrollTop = chatBox.scrollHeight;
        
        if (window.innerWidth <= 768) closeMenu();
    });
});

function linkify(text) {
    const tempDiv = document.createElement("div");
    tempDiv.textContent = text;
    let safeText = tempDiv.innerHTML;
    
    safeText = safeText.replace(/&lt;br&gt;/g, '<br>')
                       .replace(/&lt;strong&gt;/g, '<strong>')
                       .replace(/&lt;\/strong&gt;/g, '</strong>');

    const urlPattern = /((https?:\/\/)?(www\.)?[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}([^\s]*))/g;
    return safeText.replace(urlPattern, function(match) {
        let url = match;
        if (!url.startsWith('http')) url = 'http://' + url;
        return `<a href="${url}" target="_blank" rel="noopener noreferrer">${match}</a>`;
    });
}

function showTyping() {
    const wrapper = document.createElement("div");
    wrapper.classList.add("message", "bot-message");
    wrapper.id = "typing-indicator";
    const avatar = document.createElement("img");
    avatar.src = "/static/images/logo.png";
    avatar.classList.add("chat-bot-avatar");
    const contentWrapper = document.createElement("div");
    contentWrapper.classList.add("message-content");
    const bubble = document.createElement("div");
    bubble.classList.add("bubble");
    bubble.innerHTML = `<p>يكتب...</p>`;
    contentWrapper.appendChild(bubble);
    wrapper.appendChild(avatar);
    wrapper.appendChild(contentWrapper);
    chatBox.appendChild(wrapper);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function removeTyping() {
    const indicator = document.getElementById("typing-indicator");
    if (indicator) indicator.remove();
}

function addMessage(text, sender, msgId = null, originalQuestion = "") {
    const wrapper = document.createElement("div");
    wrapper.classList.add("message", sender === "user" ? "user-message" : "bot-message");
    
    if (sender === "bot") {
        const avatar = document.createElement("img");
        avatar.src = "/static/images/logo.png";
        avatar.classList.add("chat-bot-avatar");
        wrapper.appendChild(avatar);
    }

    const contentWrapper = document.createElement("div");
    contentWrapper.classList.add("message-content");
    const bubble = document.createElement("div");
    bubble.classList.add("bubble");
    
    if (sender === "bot") {
        bubble.innerHTML = `<p>${linkify(text)}</p>`;
    } else {
        const p = document.createElement("p");
        p.textContent = text;
        bubble.appendChild(p);
    }
    contentWrapper.appendChild(bubble);
    
    if (sender === "bot" && msgId) {
        const feedbackDiv = document.createElement("div");
        feedbackDiv.classList.add("feedback-btns");
        feedbackDiv.id = `fb-${msgId}`;
        feedbackDiv.dataset.question = originalQuestion;
        feedbackDiv.dataset.answer = text;
        feedbackDiv.dataset.category = currentCategory;
        
        feedbackDiv.innerHTML = `
            <button onclick="sendFeedback('up', ${msgId}, this)" title="مفيدة">👍</button>
            <button onclick="sendFeedback('down', ${msgId}, this)" title="غير مفيدة">👎</button>
        `;
        contentWrapper.appendChild(feedbackDiv);
    }
    
    wrapper.appendChild(contentWrapper);
    chatBox.appendChild(wrapper);
    chatBox.scrollTop = chatBox.scrollHeight;
}

function sendFeedback(rating, msgId, element) {
    const parentDiv = element.parentElement;
    if (parentDiv.classList.contains("rated")) return; 
    parentDiv.classList.add("rated");

    if (rating === "up") element.classList.add("rated-up");
    else element.classList.add("rated-down");

    const question = parentDiv.dataset.question;
    const answer = parentDiv.dataset.answer;
    const category = parentDiv.dataset.category;

    fetch("/feedback", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question, answer, category, rating })
    }).catch(err => console.error("فشل إرسال التقييم:", err));

    if (rating === "down") {
        const thankYouMsg = document.createElement("div");
        thankYouMsg.classList.add("thank-you-msg");
        thankYouMsg.textContent = "شكراً لتقييمك، سنعمل على تحسين الإجابة.";
        parentDiv.parentElement.appendChild(thankYouMsg); 
    }
}

function sendQuestion() {
    const text = userInput.value.trim();
    if (text === "") return;

    addMessage(text, "user");
    userInput.value = "";
    showTyping();

    fetch("/ask", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question: text, category: currentCategory })
    })
    .then(response => {
        if (!response.ok) throw new Error("Network response was not ok");
        return response.json();
    })
    .then(data => {
        setTimeout(() => {
            removeTyping();
            const msgId = Date.now();
            addMessage(data.answer, "bot", msgId, text);
        }, 700);
    })
    .catch(error => {
        removeTyping();
        addMessage("عذراً، تعذر الاتصال بالخادم حالياً. يرجى المحاولة مرة أخرى.", "bot");
    });
}

if (clearBtn) {
    clearBtn.addEventListener("click", function () {
        chatBox.innerHTML = `
            <div class="message bot-message">
                <img src="/static/images/logo.png" class="chat-bot-avatar" alt="Bot">
                <div class="message-content">
                    <div class="bubble">
                        <p>السلام عليكم ورحمة الله<br>أنا مساعد تسجيل، اكتب استفسارك وسأحاول مساعدتك</p>
                    </div>
                </div>
            </div>
        `;
        updateSuggestions(currentCategory);
    });
}

sendBtn.addEventListener("click", sendQuestion);
userInput.addEventListener("keydown", function (event) {
    if (event.key === "Enter") sendQuestion();
});

updateSuggestions(currentCategory);