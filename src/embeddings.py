from langchain_ollama import OllamaEmbeddings

from config import settings

# src/embeddings.py 的职责是：
# 根据配置选择 Embedding 模型
# 创建 Embedding 对象
# 给后续向量数据库使用


def get_embeddings():
    if settings.llm_provider == "ollama":
        return OllamaEmbeddings(
            model=settings.ollama_embedding_model,
            base_url=settings.ollama_base_url,
        )
    raise ValueError(f"暂不支持的 LLM_PROVIDER: {settings.llm_provider}")


if __name__ == "__main__":
    embeddings = get_embeddings()
    vector = embeddings.embed_query("LangChain 是一个用于构建大语言模型应用的框架。")
    print("向量生成成功")
    print("向量维度:", len(vector))
    print("前 5 个数字:", vector[:5])
