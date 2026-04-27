from langchain_ollama import ChatOllama

from config import settings

# src/llms.py 的作用是统一管理聊天模型。


def get_chat_model():
    if settings.llm_provider == "ollama":
        return ChatOllama(
            model=settings.ollama_chat_model,
            base_url=settings.ollama_base_url,
            temperature=0.2,
        )
    return ValueError(f"暂不支持的 LLM_PROVIDER: {settings.llm_provider}")


if __name__ == "__main__":
    llm = get_chat_model()

    response = llm.invoke("请用一句话解释什么是 RAG。")

    print(response.content)
