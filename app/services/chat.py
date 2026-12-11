from uuid import uuid4
from time import time

from app.schemas import (
        AssistantMessage,
        ChatCompletionChoice,
        ChatCompletionRequest,
        ChatCompletionResponse
        )


def create_mock_completion(
        request: ChatCompletionRequest
        ) -> ChatCompletionResponse:

    from uuid import uuid4
from time import time

from app.schemas import (
    AssistantMessage,
    ChatCompletionChoice,
    ChatCompletionRequest,
    ChatCompletionResponse
)


def create_mock_completion(
    request: ChatCompletionRequest
) -> ChatCompletionResponse:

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
