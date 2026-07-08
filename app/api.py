from fastapi import FastAPI
from pydantic import BaseModel
from app.llm_backend import ask_llm
app = FastAPI()
class ChatRequest(BaseModel):

    user_prompt: str
    system_prompt: str
    temperature: float
    max_tokens: int
@app.get("/")
def home():

    return {
        "message": "Welcome to my AI Chatbot API!"
    }
@app.post("/chat")
def chat(request: ChatRequest):

    answer = ask_llm(
        user_prompt=request.user_prompt,
        system_prompt=request.system_prompt,
        temperature=request.temperature,
        max_tokens=request.max_tokens
    )

    return {
        "response": answer
    }