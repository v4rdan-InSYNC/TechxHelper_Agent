
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent))

from coder import generate_code
from tools.file_tools import create_file

print("================================")
print("       DEVTEAM AI CODER")
print("================================")

task = input("\nWhat Python program should I create? ")

print("\nCoder Agent is generating code...\n")

generated_code = generate_code(task)

print("\n========= GENERATED CODE =========")
print(generated_code)

filename = input("\nEnter filename (example: addition.py): ")

result = create_file(filename, generated_code)

print("\n========= FILE CREATION =========")
print(result)
