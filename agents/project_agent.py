from langgraph.prebuilt import create_react_agent

from tools.project_summary_tool import project_summary


def create_project_agent(llm):
    agent = create_react_agent(
        model=llm,
        tools=[project_summary],
    )

    return agent