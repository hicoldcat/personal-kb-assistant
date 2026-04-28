from dataclasses import dataclass
import os

from dotenv import load_dotenv

# config.py 是项目的配置中心。
# 以后其他文件不直接读取 .env，而是统一这样用：
# from config import settings
# print(settings.ollama_chat_model)
# 这样未来从 Ollama 切换到 OpenAI，只需要改 .env，不用到处改代码。

load_dotenv()


@dataclass(frozen=True)
class Settings:
    llm_provider: str = os.getenv("LLM_PROVIDER", "ollama")

    ollama_base_url: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    ollama_chat_model: str = os.getenv("OLLAMA_CHAT_MODEL", "qwen3.5:9b")
    ollama_embedding_model: str = os.getenv(
        "OLLAMA_EMBEDDING_MODEL",
        "nomic-embed-text:latest",
    )

    openai_api_key: str = os.getenv("OPENAI_API_KEY", "")
    openai_base_url: str = os.getenv("OPENAI_BASE_URL", "")
    openai_model: str = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    openai_embedding_model: str = os.getenv(
        "OPENAI_EMBEDDING_MODEL",
        "text-embedding-3-small",
    )

    data_dir: str = os.getenv("DATA_DIR", "data")
    chroma_dir: str = os.getenv("CHROMA_DIR", "vectorstore")
    vectorstore_provider: str = os.getenv("VECTORSTORE_PROVIDER", "qdrant")
    qdrant_path: str = os.getenv("QDRANT_PATH", "qdrant_store")
    qdrant_collection: str = os.getenv("QDRANT_COLLECTION", "personal_kb")
    chunk_size: int = int(os.getenv("CHUNK_SIZE", "800"))
    chunk_overlap: int = int(os.getenv("CHUNK_OVERLAP", "120"))
    retriever_k: int = int(os.getenv("RETRIEVER_K", "4"))
    qa_workflow: str = os.getenv("QA_WORKFLOW", "chain")


settings = Settings()

if __name__ == "__main__":
    print("当前模型提供方:", settings.llm_provider)
    print("Ollama 地址:", settings.ollama_base_url)
    print("Ollama 聊天模型:", settings.ollama_chat_model)
    print("Ollama Embedding 模型:", settings.ollama_embedding_model)
    print("数据目录:", settings.data_dir)
    print("向量库目录:", settings.chroma_dir)
    print("向量库类型:", settings.vectorstore_provider)
    print("Qdrant 路径:", settings.qdrant_path)
    print("Qdrant Collection:", settings.qdrant_collection)
    print("问答工作流:", settings.qa_workflow)
