
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


def generate_code(task_description):

    response = client.interactions.create(
        model=MODEL,
        system_instruction="""
        You are the Coder Agent of DevTeam AI.

        Your responsibilities are:
        1. Understand the given development task.
        2. Generate clean and readable Python code.
        3. Follow Python best practices.
        4. Add comments where necessary.
        5. Return only the generated code.

        Do not explain the code.
        Do not use Markdown code fences.
        """,
        input=task_description
    )

    return response.output_text
