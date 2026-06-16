from dotenv import load_dotenv
import os

from schemas import ProjectInfo
from prompts.system_prompt import SYSTEM_PROMPT
from memory.project_state import project_info
from rag.retriever import retriever

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage,
)

# -----------------------------------
# Load Environment Variables
# -----------------------------------

load_dotenv(override=True)

# -----------------------------------
# Initialize LLM
# -----------------------------------

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

structured_llm = llm.with_structured_output(ProjectInfo)

# -----------------------------------
# Conversation Memory
# -----------------------------------

messages = [
    SystemMessage(content=SYSTEM_PROMPT)
]


# -----------------------------------
# RAG
# -----------------------------------

def get_context(user_input: str):

    docs = retriever.invoke(user_input)

    if not docs:
        return ""

    return "\n\n".join(doc.page_content for doc in docs)


# -----------------------------------
# Structured Extraction
# -----------------------------------

def extract_project_info(user_input: str):

    info = structured_llm.invoke(
        f"""
Extract project information from the following user message.

Return null for missing fields.

Fields:
- project_type
- business_goal
- target_audience
- required_features
- reference_website
- budget
- timeline

User Message:
{user_input}
"""
    )

    extracted = info.model_dump()

    for key, value in extracted.items():

        if value is not None:
            project_info[key] = value


# -----------------------------------
# Main Chat Function
# -----------------------------------

def chat(user_input: str):

    messages.append(
        HumanMessage(content=user_input)
    )

    # Structured Extraction

    try:
        extract_project_info(user_input)
    except Exception as e:
        print(e)

    # RAG

    try:

        context = get_context(user_input)

        if context:

            messages.append(
                SystemMessage(
                    content=f"""
Use the following company knowledge while answering.

Company Knowledge:

{context}
"""
                )
            )

    except Exception as e:
        print(e)

    # AI Response

    response = llm.invoke(messages)

    messages.append(
        AIMessage(content=response.content)
    )

    return {
        "reply": response.content,
        "project_state": project_info
    }