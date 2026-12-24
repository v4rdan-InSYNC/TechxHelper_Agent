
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











from agents.orchestrator import orchestrate

print("========================================")
print("           DEVTEAM AI")
print("     Multi-Agent Development Team")
print("========================================")

user_request = input("\nWhat do you want to build? ")

filename = input("\nEnter the Python filename (e.g. app.py): ")

orchestrate(user_request, filename)
