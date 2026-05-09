from agent.router import route_question
from agent.executor import execute_action
from agent.conversation_state import ConversationState

state = ConversationState()

print("===================================")
print(" Enterprise Operations Agent")
print(" Type 'exit' to quit")
print("===================================")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # If agent is waiting for missing info
    if state.pending_action:
        response = execute_action(
            state.pending_action,
            user_input,
            state
        )
    else:
        action = route_question(user_input)
        response = execute_action(action, user_input, state)

    # Agent asks a follow-up question
    if isinstance(response, dict) and response.get("followup"):
        print("\nAgent:", response["followup"])
    else:
        print("\nAgent Response:")
        print(response)
        state.clear()
