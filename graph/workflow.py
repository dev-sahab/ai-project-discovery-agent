from typing import TypedDict
import os

from dotenv import load_dotenv

from langgraph.graph import StateGraph, START, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage
from prompts.system_prompt import SYSTEM_PROMPT

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)


class ProjectState(TypedDict):
    user_input: str
    response: str


def project_discovery(state: ProjectState):

    response = llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=state["user_input"])
    ])

    return {
        "response": response.content
    }


builder = StateGraph(ProjectState)

builder.add_node("project_discovery", project_discovery)

builder.add_edge(START, "project_discovery")
builder.add_edge("project_discovery", END)

graph = builder.compile()