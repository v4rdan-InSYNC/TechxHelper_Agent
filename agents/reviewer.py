
import os
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"


def review_code(code):

    response = client.interactions.create(
        model=MODEL,
        system_instruction="""
        You are the Reviewer Agent of DevTeam AI.

        Your responsibilities are:
        1. Analyze the provided Python code.
        2. Identify syntax errors.
        3. Identify logical errors.
        4. Check code readability and quality.
        5. Suggest improvements.
        6. Explain any bugs you find.

        Do not rewrite the entire code.
        Return a structured code review report.
        If no issues are found, clearly say so.
        """,
        input=code
    )

    return response.output_text
