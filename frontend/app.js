const chatBox = document.getElementById("chat-box");
const messageInput = document.getElementById("message");
const sendBtn = document.getElementById("send-btn");
const projectState = document.getElementById("project-state");

function addMessage(text, type) {
  const div = document.createElement("div");
  div.className = `message ${type}`;
  div.innerHTML = text.replace(/\n/g, "<br>");
  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
}

async function sendMessage() {
  const message = messageInput.value.trim();

  if (!message) return;

  addMessage(`<strong>You:</strong><br>${message}`, "user");

  messageInput.value = "";

  try {
    const response = await fetch("/chat", {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify({
        message: message,
      }),
    });

    const data = await response.json();

    addMessage(`<strong>AI:</strong><br>${data.reply}`, "ai");

    let html = "";

    for (const key in data.project_state) {
      html += `<b>${key}</b>: ${data.project_state[key] ?? "-"}<br><br>`;
    }

    projectState.innerHTML = html;
  } catch (error) {
    addMessage("❌ Unable to connect to the backend.", "ai");

    console.error(error);
  }
}

sendBtn.addEventListener("click", sendMessage);

messageInput.addEventListener("keypress", function (e) {
  if (e.key === "Enter") {
    sendMessage();
  }
});
