import sys

from langchain_qdrant import QdrantVectorStore

from config import settings
from src.embeddings import get_embeddings

# retriever.py 负责：
# 连接已有 Chroma 向量库
# 使用同一个 Embedding 模型处理问题
# 执行相似度检索
# 返回相关 Document
# 注意：入库和检索必须使用同一个 Embedding 模型：
# 入库：nomic-embed-text:latest
# 检索：nomic-embed-text:latest
# 否则向量空间不一致，检索效果会变差。


def get_vectorstore():
    embeddings = get_embeddings()
    return QdrantVectorStore.from_existing_collection(
        embedding=embeddings,
        path=settings.qdrant_path,
        collection_name=settings.qdrant_collection,
    )


def search_documents(query: str, k: int | None = None):
    vectorstore = get_vectorstore()

    return vectorstore.similarity_search(
        query,
        k=k or settings.retriever_k,
    )


if __name__ == "__main__":
    query = " ".join(sys.argv[1:])
    if not query:
        query = input("请输入问题: ")

    docs = search_documents(query)

    print(f"检索到 {len(docs)} 个相关片段")

    for index, doc in enumerate(docs, start=1):
        print("-" * 40)
        print(f"结果 {index}")
        print(f"来源文件: {doc.metadata.get('filename')}")
        print(f"Chunk 序号: {doc.metadata.get('chunk_index')}")
        print(f"内容: {doc.page_content[:300]}")
