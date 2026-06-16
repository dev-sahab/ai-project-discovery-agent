from langchain_core.tools import tool


@tool
def project_summary(project_info: str) -> str:
    """
    Generate a simple project summary.
    """

    return f"""
Project Summary

{project_info}

Thank you for choosing Quantum Devs.
Our team will review your requirements and contact you shortly.
"""
