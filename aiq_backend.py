from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import uvicorn

app = FastAPI(title="AI-Q Backend", version="1.0.0")

class HealthResponse(BaseModel):
    status: str = "healthy"
    service: str = "aiq-backend"

class ChatRequest(BaseModel):
    message: str
    session_id: Optional[str] = None

class ChatResponse(BaseModel):
    response: str
    session_id: str

@app.get("/health", response_model=HealthResponse)
async def health():
    return HealthResponse()

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    # Echo response for testing
    return ChatResponse(
        response=f"Echo: {request.message}",
        session_id=request.session_id or "default"
    )

@app.get("/")
async def root():
    return {"service": "AI-Q Backend", "docs": "/docs", "health": "/health"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)