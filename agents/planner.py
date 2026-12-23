import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def plan_task(user_request):

    response = client.interactions.create(
        model="gemini-3.5-flash-lite",

        system_instruction="""
        You are the Planner Agent of DevTeam AI.

        Your responsibility is to:
        1. Understand the software development request.
        2. Identify the required technologies.
        3. Break the project into smaller tasks.
        4. Arrange tasks in a logical order.
        5. Explain what each task involves.

        Do not write code.
        Only create a clear development plan.
        """,

        input=user_request
    )

    return response.output_text