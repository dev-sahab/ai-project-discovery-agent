import utils.net
import utils.clients
import utils.http_session
import utils.transport
import utils.session
from services.chat_service import chat

print("🚀 Quantum Devs Mitu Project Discovery Started")

while True:

    user_input = input("\n🧑 You: ")

    if user_input.lower() == "exit":
        print("\n👋 Goodbye!")
        break

    result = chat(user_input)

    print("\n🤖 AI:")
    print(result["reply"])

    print("\n📋 Current Project State:")

    for key, value in result["project_state"].items():
        print(f"{key}: {value}")
