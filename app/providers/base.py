from abc import ABC, abstractmethod
from app.schemas import ChatCompletionRequest

class BaseProvider(ABC):

    @abstractmethod
    async def generate(
            self,
            request: ChatCompletionRequest
            ) -> str :
        pass


