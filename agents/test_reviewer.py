
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from reviewer import review_code

# Intentionally incorrect code
sample_code = """
num1 = 10
num2 = 0

result = num1 / num2

print("Result:", result)
"""

print("================================")
print("       DEVTEAM AI REVIEWER")
print("================================")

print("\nReviewer Agent is analyzing the code...\n")

review = review_code(sample_code)

print("========= CODE REVIEW REPORT =========")
print(review)
