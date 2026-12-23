
# from agents.planner import plan_task

# print("================================")
# print("       DEVTEAM AI")
# print("================================")

# user_request = input("\nWhat do you want to build? ")

# print("\nPlanner Agent is creating your plan...\n")

# plan = plan_task(user_request)

# print("========= DEVELOPMENT PLAN =========")
# print(plan)





# from tools.file_tools import create_file

# result = create_file(
#     "hello.py",
#     'print("Hello from DevTeam AI!")'
# )

# print(result)










import os
from dotenv import load_dotenv
from google import genai

from tools.file_tools import create_file, read_file, list_files

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"
tools = [
    {
        "type": "function",
        "name": "create_file",
        "description": "Creates a new file inside the project workspace.",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "Name of the file"
                },
                "content": {
                    "type": "string",
                    "description": "Content of the file"
                }
            },
            "required": ["filename", "content"]
        }
    },
    {
        "type": "function",
        "name": "read_file",
        "description": "Reads the contents of an existing workspace file.",
        "parameters": {
            "type": "object",
            "properties": {
                "filename": {
                    "type": "string",
                    "description": "Name of the file to read"
                }
            },
            "required": ["filename"]
        }
    },
    {
        "type": "function",
        "name": "list_files",
        "description": "Lists all files inside the workspace.",
        "parameters": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]

available_functions = {
    "create_file": create_file,
    "read_file": read_file,
    "list_files": list_files
}

print("================================")
print("          DEVTEAM AI")
print("================================")

user_request = input("\nWhat should I do? ")

interaction = client.interactions.create(
    model=MODEL,
    input=user_request,
    system_instruction=(
        "You are DevTeam AI, a software development assistant. "
        "Use the appropriate tools when the user requests file "
        "creation, reading, or listing. "
        "Never claim a tool succeeded unless its result confirms success."
    ),
    tools=tools
)

tool_results = []

for step in interaction.steps or []:

    if step.type == "function_call":

        print(f"\nGemini requested tool: {step.name}")
        print(f"Arguments: {step.arguments}")

        function = available_functions.get(step.name)

        if function:
            result = function(**step.arguments)
        else:
            result = "Error: Unknown tool requested."

        print(f"Tool result: {result}")

        tool_results.append({
            "type": "function_result",
            "name": step.name,
            "call_id": step.id,
            "result": {"message": str(result)}
        })

if tool_results:

    final_response = client.interactions.create(
        model=MODEL,
        previous_interaction_id=interaction.id,
        input=tool_results,
        tools=tools,
        system_instruction=(
            "Explain the tool results accurately. "
            "Never claim an operation succeeded if it returned an error."
        )
    )

    print("\n========= DEVTEAM AI RESPONSE =========")
    print(final_response.output_text)

else:
    print("\n========= DEVTEAM AI RESPONSE =========")
    print(interaction.output_text)
