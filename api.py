from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from config import settings
from src.qa import ask


app = FastAPI(
    title="Personal KB Assistant API",
    description="基于 LangChain、Ollama、Qdrant 的个人知识库问答 API",
    version="0.1.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AskRequest(BaseModel):
    question: str


class Source(BaseModel):
    filename: str
    chunk_index: int | str
    source: str = ""
    preview: str = ""


class AskResponse(BaseModel):
    answer: str
    sources: list[Source]
    workflow: str


@app.get("/")
def root():
    return {"message": "Personal KB Assistant API"}


@app.get("/api/health")
def health():
    return {"status": "ok"}


@app.get("/api/config")
def get_config():
    return {
        "llm_provider": settings.llm_provider,
        "chat_model": settings.ollama_chat_model,
        "embedding_model": settings.ollama_embedding_model,
        "vectorstore": settings.vectorstore_provider,
        "qdrant_path": settings.qdrant_path,
        "qdrant_collection": settings.qdrant_collection,
        "qa_workflow": settings.qa_workflow,
    }


@app.post("/api/ask", response_model=AskResponse)
def ask_api(request: AskRequest):
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="question 不能为空")
    try:
        result = ask(question)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    return {
        "answer": result["answer"],
        "sources": result["sources"],
        "workflow": settings.qa_workflow,
    }
