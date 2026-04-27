from langchain_qdrant import QdrantVectorStore

from config import settings
from src.embeddings import get_embeddings
from src.loaders import load_text_documents
from src.splitter import split_documents

# ingest.py 是知识库构建入口。
# 每次你新增文档或修改文档后，都运行：
# python ingest.py
# 它会重新读取文档、切分、生成向量并写入 数据库


def build_vectorstore():
    print("开始加载文档...")
    documents = load_text_documents(settings.data_dir)
    print(f"读取到 {len(documents)} 个原始文档")

    if not documents:
        print("没有找到可处理的文档，请先把 .txt 或 .md 文件放到 data 目录")
        return

    print("开始切分文档...")
    chunks = split_documents(
        documents,
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
    )
    print(f"切分得到 {len(chunks)} 个 chunks")

    print("初始化 Embedding 模型...")
    embeddings = get_embeddings()
    print("Embedding 模型初始化完成")

    print("开始写入 Qdrant 向量库...")
    QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        path=settings.qdrant_path,
        collection_name=settings.qdrant_collection,
        force_recreate=True,  # force_recreate=True 的意思是：每次运行 python ingest.py 都重新创建 collection，避免重复写入旧 chunk。学习阶段建议这样做。
    )
    print("知识库构建完成")
    print(f"向量库目录: {settings.qdrant_path}")
    print(f"Collection: {settings.qdrant_collection}")


if __name__ == "__main__":
    build_vectorstore()
