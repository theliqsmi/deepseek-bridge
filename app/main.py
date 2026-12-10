from fastapi import FastAPI
from pydantic import BaseModel, Field
from uuid import uuid4
from time import time 


# create our fastapi aplication
app = FastAPI(
        title = "DeepSeek Bridge",
        description="a local API gateway for deepseek",
        version="0.1.0"
        )

# ---------- Request models ----------

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatCompletionRequest(BaseModel):
    model: str
    messages: list[ChatMessage] = Field(min_length=1)

# ---------- Response models ----------

class AssistantMessage(BaseModel):
    role: str = "assistant"
    content: str

class ChatCompletionChoice(BaseModel):
    index: int
    message: AssistantMessage
    finish_reason: str = "stop"

class ChatCompletionResponse(BaseModel):
    id: str
    object: str = "chat.completion"
    created: int
    model: str
    choices: list[ChatCompletionChoice]

# ChatCompletionResponse.model_rebuild()

# ---------- Basic endpoints ----------
 
# define the root path of api    
@app.get("/") 
def home():
    return{
            "message":"DeepSeek bridge is running for DeepSeek",
            "status":"online"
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
    awnser = f"You said: {last_message.content}"

    return ChatCompletionResponse(
            id=f"chatcmpl-{uuid4().hex[:12]}",
            created=int(time()),
            model=request.model,
            choices=[
                ChatCompletionChoice(
                    index=0,
                    message=AssistantMessage(
                        content=awnser
                            )
                    )   
                ]   
            )
