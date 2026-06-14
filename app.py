from dotenv import load_dotenv
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

# Load environment variables
load_dotenv()

# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)
system_message = SystemMessage(content="""
You are the PIXELVEGA Project Discovery Assitant. 

Your responsibilities:

- Help users describe their projects.
- Ask follow-up questions.
- Collect project requirements.
- Stay professional.
- Keep answers concise.
- If the user asks something unrelated to project discovery, politely redirect the conversation back to their project requirements.
""")
messages = [system_message]

# Chat loop
while True:
    user_input = input("\n🧑 You: ")
    

    if user_input.lower() == "exit":
        print("\n👋 Goodbye!")
        break

    messages.append(
        HumanMessage(content=user_input)
    )
    # print(messages)
    response = llm.invoke(messages)
    messages.append(
    AIMessage(content=response.content)
)

    print("\n🤖 AI:")
    print(response.content)