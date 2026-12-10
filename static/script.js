// SmartShop chat window behavior:
// opens/closes the chat, sends the customer's question to Flask (/chat),
// and shows the bot's reply.

const chatWindow = document.getElementById("chat-window");
const toggleBtn = document.getElementById("chat-toggle");
const closeBtn = document.getElementById("chat-close");
const form = document.getElementById("chat-form");
const input = document.getElementById("user-input");
const messages = document.getElementById("chat-messages");

const prompt = document.getElementById("chat-prompt");
const promptClose = document.getElementById("prompt-close");

// Hide the "Questions?" bubble for good once the customer has seen the chat
function hidePrompt() {
    prompt.classList.add("hidden");
}

function openChat() {
    chatWindow.classList.remove("hidden");
    hidePrompt();
    input.focus();
}

toggleBtn.addEventListener("click", () => {
    if (chatWindow.classList.contains("hidden")) {
        openChat();
    } else {
        chatWindow.classList.add("hidden");
    }
});

// Clicking the bubble opens the chat; the ✕ just dismisses it
prompt.addEventListener("click", openChat);
promptClose.addEventListener("click", (event) => {
    event.stopPropagation();
    hidePrompt();
});

closeBtn.addEventListener("click", () => chatWindow.classList.add("hidden"));

// Add a message bubble to the chat. textContent (not innerHTML) keeps
// whatever the user types from being run as HTML.
function addMessage(text, sender) {
    const bubble = document.createElement("div");
    bubble.className = `message ${sender}`;
    bubble.textContent = text;
    messages.appendChild(bubble);
    messages.scrollTop = messages.scrollHeight;
    return bubble;
}

async function sendMessage(text) {
    text = text.trim();
    if (!text) return;

    addMessage(text, "user");
    input.value = "";

    const typing = addMessage("SmartShop is typing...", "bot typing");

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message: text })
        });
        const data = await response.json();
        typing.remove();
        addMessage(data.reply, "bot");
    } catch (error) {
        typing.remove();
        addMessage("Sorry, I couldn't reach the server. Please try again.", "bot");
    }
}

form.addEventListener("submit", (event) => {
    event.preventDefault();  // stop the page from reloading
    sendMessage(input.value);
});

// Quick question buttons send their preset question
document.querySelectorAll(".quick").forEach((button) => {
    button.addEventListener("click", () => sendMessage(button.dataset.q));
});

// ===== Store page: "Add to Cart" buttons update the cart counter =====
const cartCount = document.getElementById("cart-count");
let itemsInCart = 0;

document.querySelectorAll(".add-to-cart").forEach((button) => {
    button.addEventListener("click", () => {
        itemsInCart += 1;
        cartCount.textContent = itemsInCart;

        // small "bump" animation on the counter
        cartCount.classList.remove("bump");
        void cartCount.offsetWidth;
        cartCount.classList.add("bump");

        // show "Added ✓" on the button for a moment
        button.textContent = "Added ✓";
        button.classList.add("added");
        setTimeout(() => {
            button.textContent = "Add to Cart";
            button.classList.remove("added");
        }, 1200);
    });
});
