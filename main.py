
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

from tools.file_tools import create_file

# Load API key
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

MODEL = "gemini-3.5-flash-lite"

# Tell Gemini which tool is available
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
                    "description": "Name of the file to create"
                },
                "content": {
                    "type": "string",
                    "description": "Content to write inside the file"
                }
            },
            "required": ["filename", "content"]
        }
    }
]

# Connect the tool name to the actual Python function
available_functions = {
    "create_file": create_file
}

print("================================")
print("          Hello Sir")
print("================================")

user_request = input("\nWhat should I do? ")

# Ask Gemini to decide whether to use the tool
interaction = client.interactions.create(
    model=MODEL,
    input=user_request,
    system_instruction=(
        "You are DevTeam AI. "
        "Use the create_file tool when the user explicitly requests "
        "creating a file. Never claim a file was created unless "
        "the tool returns success."
    ),
    tools=tools
)

# Check whether Gemini requested a function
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
            "result": {"message": result}
        })

# Send the tool result back to Gemini
if tool_results:

    final_response = client.interactions.create(
        model=MODEL,
        previous_interaction_id=interaction.id,
        input=tool_results,
        tools=tools,
        system_instruction=(
            "You are DevTeam AI. Explain the tool result accurately. "
            "Do not claim success if the tool returned an error."
        )
    )

    print("\n========= DEVTEAM AI RESPONSE =========")
    print(final_response.output_text)

else:
    print("\n========= DEVTEAM AI RESPONSE =========")
    print(interaction.output_text)


from tools.file_tools import read_file

result = read_file("calculator.py")

print(result)

from tools.file_tools import read_file, list_files

print("\n===== FILE CONTENT =====")
print(read_file("calculator.py"))

print("\n===== WORKSPACE FILES =====")
print(list_files())