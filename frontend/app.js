const chatBox = document.getElementById("chat-box");
const messageInput = document.getElementById("message");
const sendBtn = document.getElementById("send-btn");
const projectState = document.getElementById("project-state");
const chatForm = document.getElementById("chat-form");
const statusIndicator = document.getElementById("status-indicator");

let typingIndicator = null;

function scrollToBottom() {
  chatBox.scrollTop = chatBox.scrollHeight;
}

function setStatus(status) {
  const isUpdating = status === "updating";
  statusIndicator.textContent = isUpdating ? "Updating" : "Ready";
  statusIndicator.className = `status-pill ${isUpdating ? "updating" : "ready"}`;
}

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function renderInlineMarkdown(value) {
  let text = escapeHtml(value);

  text = text.replace(/`([^`]+)`/g, "<code>$1</code>");
  text = text.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  text = text.replace(/\*([^*]+)\*/g, "<em>$1</em>");
  text = text.replace(
    /\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g,
    '<a href="$2" target="_blank" rel="noopener noreferrer">$1</a>',
  );

  return text;
}

function renderMarkdown(markdown) {
  const lines = String(markdown || "").replace(/\r\n/g, "\n").split("\n");
  const html = [];
  let listType = null;
  let paragraph = [];
  let inCodeBlock = false;
  let codeLines = [];

  function flushParagraph() {
    if (paragraph.length) {
      html.push(`<p>${paragraph.join("<br>")}</p>`);
      paragraph = [];
    }
  }

  function closeList() {
    if (listType) {
      html.push(`</${listType}>`);
      listType = null;
    }
  }

  lines.forEach((line) => {
    if (line.trim().startsWith("```")) {
      if (inCodeBlock) {
        html.push(`<pre><code>${escapeHtml(codeLines.join("\n"))}</code></pre>`);
        codeLines = [];
        inCodeBlock = false;
      } else {
        flushParagraph();
        closeList();
        inCodeBlock = true;
      }
      return;
    }

    if (inCodeBlock) {
      codeLines.push(line);
      return;
    }

    if (!line.trim()) {
      flushParagraph();
      closeList();
      return;
    }

    const heading = line.match(/^(#{1,3})\s+(.+)$/);
    if (heading) {
      flushParagraph();
      closeList();
      const level = heading[1].length;
      html.push(`<h${level}>${renderInlineMarkdown(heading[2])}</h${level}>`);
      return;
    }

    const bullet = line.match(/^\s*[-*]\s+(.+)$/);
    if (bullet) {
      flushParagraph();
      if (listType !== "ul") {
        closeList();
        listType = "ul";
        html.push("<ul>");
      }
      html.push(`<li>${renderInlineMarkdown(bullet[1])}</li>`);
      return;
    }

    const numbered = line.match(/^\s*\d+\.\s+(.+)$/);
    if (numbered) {
      flushParagraph();
      if (listType !== "ol") {
        closeList();
        listType = "ol";
        html.push("<ol>");
      }
      html.push(`<li>${renderInlineMarkdown(numbered[1])}</li>`);
      return;
    }

    const quote = line.match(/^\s*>\s+(.+)$/);
    if (quote) {
      flushParagraph();
      closeList();
      html.push(`<blockquote>${renderInlineMarkdown(quote[1])}</blockquote>`);
      return;
    }

    closeList();
    paragraph.push(renderInlineMarkdown(line));
  });

  if (inCodeBlock) {
    html.push(`<pre><code>${escapeHtml(codeLines.join("\n"))}</code></pre>`);
  }

  flushParagraph();
  closeList();

  return html.join("");
}

function formatLabel(key) {
  return key
    .replace(/_/g, " ")
    .replace(/\b\w/g, (letter) => letter.toUpperCase());
}

function isEmptyValue(value) {
  return (
    value === null ||
    value === undefined ||
    value === "" ||
    (Array.isArray(value) && value.length === 0)
  );
}

function formatValue(value) {
  if (isEmptyValue(value)) {
    return "Not specified";
  }

  if (Array.isArray(value)) {
    return value.join(", ");
  }

  if (typeof value === "object") {
    return JSON.stringify(value);
  }

  return String(value);
}

function createMessage(text, type) {
  const row = document.createElement("div");
  row.className = `message-row ${type}-row`;

  const avatar = document.createElement("div");
  avatar.className = type === "user" ? "user-avatar" : "assistant-avatar";
  avatar.textContent = type === "user" ? "You" : "AI";

  const bubble = document.createElement("div");
  bubble.className = `message ${type}`;

  const author = document.createElement("p");
  author.className = "message-author";
  author.textContent = type === "user" ? "You" : "Mitu";

  const body = document.createElement("div");
  body.className = type === "ai" ? "markdown-body" : "plain-body";

  if (type === "ai") {
    body.innerHTML = renderMarkdown(text);
  } else {
    body.textContent = text;
  }

  bubble.appendChild(author);
  bubble.appendChild(body);

  if (type === "user") {
    row.appendChild(bubble);
    row.appendChild(avatar);
  } else {
    row.appendChild(avatar);
    row.appendChild(bubble);
  }

  chatBox.appendChild(row);
  scrollToBottom();
}

function showTypingIndicator() {
  typingIndicator = document.createElement("div");
  typingIndicator.className = "message-row ai-row";
  typingIndicator.innerHTML = `
    <div class="assistant-avatar">AI</div>
    <div class="message ai">
      <p class="message-author">Mitu</p>
      <div class="typing-dots" aria-label="Assistant is typing">
        <span></span>
        <span></span>
        <span></span>
      </div>
    </div>
  `;

  chatBox.appendChild(typingIndicator);
  scrollToBottom();
}

function hideTypingIndicator() {
  if (typingIndicator) {
    typingIndicator.remove();
    typingIndicator = null;
  }
}

function setLoading(isLoading) {
  sendBtn.disabled = isLoading;
  messageInput.disabled = isLoading;
  sendBtn.querySelector("span").textContent = isLoading ? "Sending" : "Send";
  setStatus(isLoading ? "updating" : "ready");
}

function renderProjectState(state) {
  projectState.innerHTML = "";

  if (!state || Object.keys(state).length === 0) {
    const empty = document.createElement("div");
    empty.className = "empty-state";
    empty.textContent = "Project details will appear here as you chat.";
    projectState.appendChild(empty);
    return;
  }

  Object.entries(state).forEach(([key, value]) => {
    const item = document.createElement("div");
    item.className = "state-item";

    const label = document.createElement("p");
    label.className = "state-label";
    label.textContent = formatLabel(key);

    const content = document.createElement("p");
    content.className = `state-value ${isEmptyValue(value) ? "empty" : ""}`;
    content.textContent = formatValue(value);

    item.appendChild(label);
    item.appendChild(content);
    projectState.appendChild(item);
  });
}

async function sendMessage() {
  const message = messageInput.value.trim();

  if (!message || sendBtn.disabled) return;

  createMessage(message, "user");
  messageInput.value = "";
  setLoading(true);
  showTypingIndicator();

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

    if (!response.ok) {
      throw new Error("Request failed");
    }

    const data = await response.json();

    hideTypingIndicator();
    createMessage(data.reply || "I received your message.", "ai");
    renderProjectState(data.project_state);
  } catch (error) {
    hideTypingIndicator();
    createMessage("Unable to connect to the backend. Please try again.", "ai");
    console.error(error);
  } finally {
    setLoading(false);
    messageInput.focus();
  }
}

chatForm.addEventListener("submit", function (event) {
  event.preventDefault();
  sendMessage();
});

messageInput.addEventListener("keydown", function (event) {
  if (event.key === "Enter") {
    event.preventDefault();
    sendMessage();
  }
});
