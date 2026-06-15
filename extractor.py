from langchain_core.messages import HumanMessage


def extract_project_info(llm, user_message):
    prompt = f"""
Extract the project information from the user's message.

Return ONLY valid JSON.

Fields:

- project_type
- business_goal
- target_audience
- required_features
- reference_website
- budget
- timeline

If any field is missing, return null.

User Message:
{user_message}
"""

    response = llm.invoke([
        HumanMessage(content=prompt)
    ])

    return response.content