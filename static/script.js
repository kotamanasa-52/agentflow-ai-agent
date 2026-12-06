
const chatBox = document.getElementById("chatBox");
const userInput = document.getElementById("userInput");
const sendButton = document.getElementById("sendButton");
const statusText = document.getElementById("status");

function addMessage(role, message) {
    const messageDiv = document.createElement("div");
    messageDiv.className = `message ${role}`;

    const heading = document.createElement("strong");
    heading.textContent = role === "user" ? "You:" : "AgentFlow:";

    const paragraph = document.createElement("p");
    paragraph.textContent = message;

    messageDiv.appendChild(heading);
    messageDiv.appendChild(paragraph);

    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
    const message = userInput.value.trim();

    if (!message) {
        statusText.textContent = "Please enter a message.";
        return;
    }

    addMessage("user", message);
    userInput.value = "";
    sendButton.disabled = true;
    statusText.textContent = "AgentFlow is thinking...";

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ message: message })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong.");
        }

        addMessage("assistant", data.response);
        statusText.textContent = data.action === "error"
            ? "The agent encountered an error."
            : `Action performed: ${data.action}`;

    } catch (error) {
        addMessage("assistant", error.message);
        statusText.textContent = "Request failed.";
    } finally {
        sendButton.disabled = false;
        userInput.focus();
    }
}

async function clearChat() {
    try {
        const response = await fetch("/clear", {
            method: "POST"
        });

        if (!response.ok) {
            throw new Error("Could not clear chat.");
        }

        chatBox.replaceChildren();
        statusText.textContent = "Chat history cleared.";

    } catch (error) {
        statusText.textContent = error.message;
    }
}

userInput.addEventListener("keydown", function(event) {
    if (event.key === "Enter") {
        sendMessage();
    }
});

function sendSuggestedPrompt(message) {
    userInput.value = message;
    sendMessage();
}
