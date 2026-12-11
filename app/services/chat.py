from uuid import uuid4
from time import time

from app.schemas import (
    ChatCompletionRequest,
    ChatCompletionResponse,
    ChatCompletionChoice,
    AssistantMessage
)

from app.providers.base import BaseProvider


async def create_completion(
    request: ChatCompletionRequest,
    provider: BaseProvider
) -> ChatCompletionResponse:

    answer = await provider.generate(request)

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
