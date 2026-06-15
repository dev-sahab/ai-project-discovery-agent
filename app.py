from dotenv import load_dotenv
import os

from schemas import ProjectInfo
from prompts.system_prompt import SYSTEM_PROMPT
from memory.project_state import project_info

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

from dotenv import load_dotenv
import os

load_dotenv(override=True)

print("Loaded API Key:", os.getenv("GOOGLE_API_KEY")[:12])

# -----------------------------
# Initialize Gemini
# -----------------------------
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

# Structured Output
structured_llm = llm.with_structured_output(ProjectInfo)

# Conversation Memory
messages = [
    SystemMessage(content=SYSTEM_PROMPT)
]


# -----------------------------
# Extract Project Information
# -----------------------------
def extract_project_info(user_input: str):

    info = structured_llm.invoke(
        f"""
Extract project information from the following user message.

Return null for missing values.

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

    print("\n📥 Extracted Data:")
    print(info)

    extracted = info.model_dump()

    for key, value in extracted.items():
        if value is not None:
            project_info[key] = value


# -----------------------------
# Start Application
# -----------------------------
print("🚀 PIXELVEGA Project Discovery Assistant Started")

while True:

    user_input = input("\n🧑 You: ")

    if user_input.lower() == "exit":
        print("\n👋 Goodbye!")
        break

    # Save User Message
    messages.append(
        HumanMessage(content=user_input)
    )

    # Extract Structured Data
    extract_project_info(user_input)

    # Generate AI Response
    response = llm.invoke(messages)

    # Save AI Response
    messages.append(
        AIMessage(content=response.content)
    )

    # Print AI Response
    print("\n🤖 AI:")
    print(response.content)

    # Print Current State
    print("\n📋 Current Project State:")
    print(project_info)