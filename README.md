# 🤖 Quantum Devs Project Discovery Assistant

An AI-powered Project Discovery Assistant that helps clients describe their software project requirements through a natural conversation.

The assistant automatically extracts project information, remembers previous responses, retrieves company knowledge using Retrieval-Augmented Generation (RAG), and generates intelligent follow-up questions.

---

# 🚀 Features

- 💬 AI-powered project discovery conversation
- 🧠 Google Gemini 2.5 Flash integration
- 📄 Structured information extraction using Pydantic
- 🗂️ Conversation memory
- 🔍 Retrieval-Augmented Generation (RAG)
- 📚 Chroma Vector Database
- 🤗 Sentence Transformers Embeddings
- ⚡ FastAPI REST API
- 🌐 HTML/CSS/JavaScript Frontend
- 🏗️ Modular Backend Architecture

---

# 🛠️ Tech Stack

- Python 3.14
- Google Gemini API
- LangChain
- LangGraph
- FastAPI
- ChromaDB
- Sentence Transformers
- HuggingFace Embeddings
- HTML
- CSS
- JavaScript

---

# 📂 Project Structure

```text
ai-project-discovery-agent/

frontend/
│── index.html
│── style.css
│── app.js

memory/
prompts/
rag/
routers/
services/

api.py
app.py
schemas.py
requirements.txt
README.md
```

---

# ⚙️ Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

#### Windows

```bash
venv\Scripts\activate
```

#### macOS/Linux

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Create a `.env` file

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

---

# ▶️ Run the Terminal Application

```bash
python app.py
```

---

# 🌐 Run the Web Application

```bash
uvicorn api:app --reload
```

Open your browser:

```
http://127.0.0.1:8000
```

---

# 🧠 AI Workflow

1. User describes the project idea.
2. Gemini extracts structured project information.
3. Project state is updated.
4. Relevant company knowledge is retrieved using RAG.
5. Gemini generates a contextual response.
6. FastAPI returns the response.
7. Frontend displays the AI response and project state.

---

# 📋 Example Conversation

### User

```
I need an ecommerce website with a budget of $5000.
```

### AI

```
Great! What type of products will you be selling?
```

### Project State

```
Project Type: Ecommerce Website
Budget: $5000
Timeline: Not Specified
```

---

# 📡 API Endpoint

## POST `/chat`

### Request

```json
{
  "message": "I need an ecommerce website."
}
```

### Response

```json
{
  "reply": "Great! What type of products will you be selling?",
  "project_state": {
    "project_type": "ecommerce website",
    "business_goal": null,
    "target_audience": null,
    "required_features": null,
    "reference_website": null,
    "budget": "$5000",
    "timeline": null
  }
}
```

---

# 👨‍💻 Author

**Shahab Uddin**

---

# 📄 License

This project was developed for educational purposes.
