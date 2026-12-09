from fastapi import FastAPI
from pydantic import BaseModel

#create our fastapi aplication
app = FastAPI(
        title = "DeepSeek Bridge",
        description="a local API gateway for deepseek",
        version="0.1.0"
        )

#define the structure of incoming chat requests
class ChatRequest(BaseModel):
    message: str

# define the root path of api    
@app.get("/")
def home():
    return{
            "message":"DeepSeek bridge is running for DeepSeek",
            "status":"online"
            }

# define the health path of api for health check
@app.get("/health")
def health_check():
    return {
            "status": "healthy"
            }

# define the chat path of api
@app.post("/chat")
def chat(request: ChatRequest):
    return {
            "recived_message": request.message,
            "status": "message recived"
            }

