from fastapi import FastAPI

#create our fastapi aplication
app = FastAPI(
        title = "DeepSeek Bridge",
        description="a local API gateway for deepseek",
        version="0.1.0"
        )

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
