from fastapi import FastAPI

from app.schemas import (
    ChatCompletionRequest,
    ChatCompletionResponse
)

from app.services.chat import create_completion
from app.providers.mock import MockProvider


app = FastAPI(
    title="DeepSeek Bridge",
    description="A local API gateway for DeepSeek",
    version="0.1.0"
)


# Create our provider
provider = MockProvider()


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


@app.post(
    "/v1/chat/completions",
    response_model=ChatCompletionResponse
)
async def create_chat_completion(
    request: ChatCompletionRequest
):

    return await create_completion(request, provider)
