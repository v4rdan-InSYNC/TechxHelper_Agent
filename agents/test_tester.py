
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from tester import test_code

print("================================")
print("       DEVTEAM AI TESTER")
print("================================")

print("\nTester Agent is executing calculator.py...\n")

result = test_code("calculator.py")

print("========= TEST RESULTS =========")
print("Status:", result["status"])
print("Output:", result["output"])
print("Errors:", result["error"])
