# from dotenv import load_dotenv
# import os

# from langchain_google_genai import ChatGoogleGenerativeAI

# load_dotenv()

# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.0-flash",
#     google_api_key=os.getenv("GOOGLE_API_KEY"),
# )

# response = llm.invoke("Say only: Hello")

# print(response.content)


# # from dotenv import load_dotenv
# # import os

# # load_dotenv()

# # print(os.getenv("GOOGLE_API_KEY"))

from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Say only Hello"
)

print(response.text)