from src.llms import get_chat_model
from src.prompts import QA_PROMPT
from src.retriever import search_documents

# chains.py 是第一个完整问答链：
# 问题
#   ↓
# 检索相关文档
#   ↓
# 格式化上下文
#   ↓
# 套入 Prompt
#   ↓
# 调用本地 qwen 模型
#   ↓
# 返回答案和来源


def format_documents(docs) -> str:
    if not docs:
        return ""
    formatted = []
    for index, doc in enumerate(docs, start=1):
        source = doc.metadata.get("filename", "未知来源")
        chunk_index = doc.metadata.get("chunk_index", "未知片段")
        formatted.append(
            f"资料片段 {index}\n"
            f"来源文件: {source}\n"
            f"片段序号: {chunk_index}\n"
            f"内容:\n{doc.page_content}"
        )
    return "\n\n".join(formatted)


def format_sources(docs) -> list[dict]:
    sources = []
    seen = set()
    for doc in docs:
        filename = doc.metadata.get("filename", "未知来源")
        chunk_index = doc.metadata.get("chunk_index", "未知片段")
        key = (filename, chunk_index)

        if key in seen:
            continue

        seen.add(key)

        preview = " ".join(doc.page_content.split())[:300]

        sources.append(
            {
                "filename": filename,
                "chunk_index": chunk_index,
                "source": doc.metadata.get("source", ""),
                "preview": preview,
            }
        )
    return sources


def answer_question(question: str) -> dict:
    docs = search_documents(question)
    context = format_documents(docs)
    if not context:
        return {
            "answer": "我在知识库中没有找到相关信息。",
            "sources": [],
        }
    llm = get_chat_model()
    prompt_value = QA_PROMPT.invoke(
        {
            "context": context,
            "question": question,
        }
    )
    response = llm.invoke(prompt_value)
    return {
        "answer": response.content,
        "sources": format_sources(docs),
    }


if __name__ == "__main__":
    question = input("请输入问题: ")
    result = answer_question(question)
    print("\n答案：")
    print(result["answer"])
    print("\n参考来源：")
    for index, source in enumerate(result["sources"], start=1):
        print(f"{index}. {source['filename']} " f"(chunk {source['chunk_index']})")
