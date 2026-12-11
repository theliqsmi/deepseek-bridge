from app.providers.base import BaseProvider
from app.schemas import ChatCompletionRequest


class MockProvider(BaseProvider):

    async def generate(
        self,
        request: ChatCompletionRequest
    ) -> str:

        last_message = request.messages[-1]

        return f"You said: {last_message.content}"
