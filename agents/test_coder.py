print("TEST FILE IS RUNNING!")

from coder import generate_code

print("\nCoder Agent is starting...\n")

task = "Write a Python program to add two numbers."

generated_code = generate_code(task)

print("\n========= GENERATED CODE =========")
print(generated_code)