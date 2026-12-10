from fastapi import FastAPI
from uuid import uuid4
from time import time

# Import our data models from schemas.py
from app.schemas import (
    AssistantMessage,
    ChatCompletionChoice,
    ChatCompletionRequest,
    ChatCompletionResponse
)


# ---------- Application ----------

app = FastAPI(
    title="DeepSeek Bridge",
    description="A local API gateway for DeepSeek",
    version="0.1.0"
)


# ---------- Basic endpoints ----------

@app.get("/")
def home():
    return {
        "message": "DeepSeek Bridge is running!",
        "status": "online"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# ---------- Chat completion endpoint ----------

@app.post(
    "/v1/chat/completions",
    response_model=ChatCompletionResponse
)
def create_chat_completion(request: ChatCompletionRequest):

    last_message = request.messages[-1]

    answer = f"You said: {last_message.content}"

    return ChatCompletionResponse(
        id=f"chatcmpl-{uuid4().hex[:12]}",
        created=int(time()),
        model=request.model,
        choices=[
            ChatCompletionChoice(
                index=0,
                message=AssistantMessage(
                    content=answer
                )
            )
        ]
    )
