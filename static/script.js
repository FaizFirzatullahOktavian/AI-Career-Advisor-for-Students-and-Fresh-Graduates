// static/script.js

// Global function untuk send message
async function sendMessage() {
    const input = document.getElementById("message");
    if (!input) {
        console.error("[ERROR] Message input not found");
        return;
    }

    const message = input.value.trim();
    console.log("[Chat] sendMessage called with:", message);

    if (!message) {
        return;
    }

    // Disable input
    input.disabled = true;
    const sendBtn = document.querySelector(".chat-send-btn");
    if (sendBtn) sendBtn.disabled = true;

    try {
        // Add user message to chat
        addMessageToChat(message, "user");
        input.value = "";

        // Show loading
        showTypingIndicator();

        // Send to server
        console.log("[Chat] Fetching /chat endpoint");
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        console.log("[Chat] Response status:", response.status);

        if (!response.ok) {
            throw new Error(`HTTP ${response.status}`);
        }

        const data = await response.json();
        console.log("[Chat] Response received:", data);

        removeTypingIndicator();

        if (data.status === "success") {
            addMessageToChat(data.response, "ai");
        } else {
            addMessageToChat("Error: " + data.response, "ai");
        }
    } catch (error) {
        console.error("[Chat] Error:", error);
        removeTypingIndicator();
        addMessageToChat("Maaf, ada error: " + error.message, "ai");
    } finally {
        input.disabled = false;
        if (sendBtn) sendBtn.disabled = false;
        input.focus();
    }
}

// Add message to chat box
function addMessageToChat(message, role) {
    const chatBox = document.getElementById("chat-box");
    if (!chatBox) {
        console.error("[ERROR] Chat box not found");
        return;
    }

    const msgDiv = document.createElement("div");
    msgDiv.className = role === "user" ? "user-msg" : "ai-msg";

    const avatar = document.createElement("div");
    avatar.className = "msg-avatar";
    avatar.textContent = role === "user" ? "👤" : "🤖";

    const content = document.createElement("div");
    content.className = "msg-content";

    const bubble = document.createElement("div");
    bubble.className = "msg-bubble";

    // Format message
    let formatted = String(message)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/\n/g, "<br>");

    bubble.innerHTML = formatted;

    content.appendChild(bubble);
    msgDiv.appendChild(avatar);
    msgDiv.appendChild(content);
    chatBox.appendChild(msgDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Show typing indicator
function showTypingIndicator() {
    const chatBox = document.getElementById("chat-box");
    if (!chatBox) return;

    removeTypingIndicator();

    const typingDiv = document.createElement("div");
    typingDiv.className = "ai-msg typing-indicator";
    typingDiv.id = "typing-indicator";

    const avatar = document.createElement("div");
    avatar.className = "msg-avatar";
    avatar.textContent = "🤖";

    const content = document.createElement("div");
    content.className = "msg-content";

    const bubble = document.createElement("div");
    bubble.className = "msg-bubble";
    bubble.innerHTML = '<div class="typing-dots"><span></span><span></span><span></span></div>';

    content.appendChild(bubble);
    typingDiv.appendChild(avatar);
    typingDiv.appendChild(content);

    chatBox.appendChild(typingDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

// Remove typing indicator
function removeTypingIndicator() {
    const indicator = document.getElementById("typing-indicator");
    if (indicator) indicator.remove();
}

// Initialize when page loads
document.addEventListener("DOMContentLoaded", function() {
    console.log("[Init] Page loaded, initializing chat");

    // Setup form
    const form = document.querySelector("form");
    const loading = document.getElementById("loading");

    if (form) {
        form.addEventListener("submit", function() {
            if (loading) loading.style.display = "block";
        });
    }

    // Setup file upload
    const fileInput = document.getElementById("cv");
    const fileName = document.getElementById("file-name");

    if (fileInput && fileName) {
        fileInput.addEventListener("change", function() {
            if (fileInput.files.length > 0) {
                fileName.innerText = "📄 " + fileInput.files[0].name;
                fileName.style.color = "#10b981";
            } else {
                fileName.innerText = "Belum ada file dipilih";
                fileName.style.color = "#64748b";
            }
        });
    }

    // Setup chat input
    const messageInput = document.getElementById("message");
    if (messageInput) {
        messageInput.addEventListener("keydown", function(e) {
            if (e.key === "Enter" && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });
    }

    // Setup send button
    const sendBtn = document.querySelector(".chat-send-btn");
    if (sendBtn) {
        sendBtn.addEventListener("click", sendMessage);
    }

    console.log("[Init] Setup complete");
});
