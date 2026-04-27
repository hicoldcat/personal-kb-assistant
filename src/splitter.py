from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from src.loaders import load_text_documents

# splitter.py 做了两件事：
# 把一个长文本切成多个小片段
# 把每个片段和原始文件来源信息绑定起来


# chunk_size	每个文本片段最大长度
# chunk_overlap	相邻片段之间重复多少字符
# 为什么需要 chunk_overlap？ 因为直接切分可能把一句话切断，保留一部分重叠内容可以减少上下文丢失。
def split_documents(
    documents: list[Document],
    chunk_size: int = 200,
    chunk_overlap: int = 40,
) -> list[Document]:

    # RecursiveCharacterTextSplitter 是 LangChain 常用文本切分器。
    # 它会按优先级尝试用这些分隔符切分：
    # 段落
    # 换行
    # 句子
    # 空格
    # 字符
    # 它比我们手写的固定长度切分更合理，因为它会尽量保留自然文本结构。
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
    )

    chunks = splitter.split_documents(documents)

    for index, chunk in enumerate(chunks, start=1):
        chunk.metadata["chunk_index"] = index

    return chunks


if __name__ == "__main__":
    docs = load_text_documents()
    chunks = split_documents(docs)

    print(f"原始文档数量: {len(docs)}")
    print(f"切分后 chunk 数量: {len(chunks)}")

    for index, chunk in enumerate(chunks, start=1):
        print("-" * 40)
        print(f"Chunk {index}")
        print(f"来源文件: {chunk.metadata['filename']}")
        print(f"Chunk 序号: {chunk.metadata['chunk_index']}")
        print(f"内容预览: {chunk.page_content[:100]}")
