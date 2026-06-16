from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel

from services.chat_service import chat

app = FastAPI(title="Quantum Devs Mitu Project Discovery API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return FileResponse("frontend/index.html")


@app.post("/chat")
def chat_api(request: ChatRequest):
    return chat(request.message)


app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")
