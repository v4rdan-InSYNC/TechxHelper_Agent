from .planner import plan_task
from .coder import generate_code
from .reviewer import review_code
from .tester import test_code

import sys
from pathlib import Path

# Add the main project directory to Python's path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from tools.file_tools import create_file


def orchestrate(user_request, filename):

    print("\n========== PLANNER AGENT ==========")

    plan = plan_task(user_request)
    print(plan)

    print("\n========== CODER AGENT ==========")

    generated_code = generate_code(plan)
    print("Code generated successfully!")

    print("\n========== REVIEWER AGENT ==========")

    review = review_code(generated_code)
    print(review)

    print("\n========== FILE CREATION ==========")

    result = create_file(filename, generated_code)
    print(result)

    if not str(result).startswith("Successfully created"):
        return

    print("\n========== TESTER AGENT ==========")

    test_result = test_code(filename)

    print("Status:", test_result["status"])
    print("Output:", test_result["output"])
    print("Errors:", test_result["error"])

    print("\n========== DEVTEAM AI COMPLETED ==========")
