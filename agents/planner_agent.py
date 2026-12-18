from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate

from config.settings import get_llm


def create_planner_agent():

    llm_config = get_llm()

    llm = ChatGoogleGenerativeAI(
        **llm_config
    )

    planner_prompt = PromptTemplate.from_template("""
You are an expert AI project planner.

Your responsibility is to break a large user goal
into manageable phases and smaller tasks.

For the given goal, provide:

1. Project Overview
2. High-Level Phases
3. Subtasks for Each Phase
4. Expected Deliverables
5. Dependencies Between Phases
6. Final Completion Criteria

Make the plan practical, detailed and easy to follow.

User Goal:
{goal}
""")

    planner_chain = planner_prompt | llm

    return planner_chain