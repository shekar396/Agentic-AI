from fastapi import FastAPI
from pydantic import BaseModel

from agent.router import route_question
from agent.executor import execute_action
from agent.conversation_state import ConversationState


app = FastAPI()

state = ConversationState()


class ChatRequest(BaseModel):
    message: str


@app.post("/chat")
def chat(req: ChatRequest):

    if state.pending_action:

        response = execute_action(
            state.pending_action,
            req.message,
            state,
        )

    else:

        action = route_question(req.message)

        response = execute_action(
            action,
            req.message,
            state,
        )

    return response