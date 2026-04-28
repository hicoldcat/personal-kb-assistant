from typing import TypedDict, Literal

from langchain_core.documents import Document
from langgraph.graph import END, START, StateGraph

from src.chains import format_documents, format_sources
from src.llms import get_chat_model
from src.prompts import QA_PROMPT
from src.retriever import search_documents


class QAState(TypedDict):
    question: str
    documents: list[Document]
    context: str
    answer: str
    sources: list[dict]


def retrieve(state: QAState) -> QAState:
    docs = search_documents(state["question"])
    return {
        **state,
        "documents": docs,
        "context": format_documents(docs),
        "sources": format_sources(docs),
    }


def should_generate(state: QAState) -> Literal["generate", "no_answer"]:
    if not state["documents"]:
        return "no_answer"
    if not state["context"].strip():
        return "no_answer"
    return "generate"


def generate(state: QAState) -> QAState:
    llm = get_chat_model()
    prompt_value = QA_PROMPT.invoke(
        {
            "context": state["context"],
            "question": state["question"],
        }
    )
    response = llm.invoke(prompt_value)
    return {
        **state,
        "answer": response.content,
    }


def no_answer(state: QAState) -> QAState:
    return {
        **state,
        "answer": "我在知识库中没有找到相关信息。",
        "sources": [],
    }


def build_graph():
    graph = StateGraph(QAState)
    graph.add_node("retrieve", retrieve)
    graph.add_node("generate", generate)
    graph.add_node("no_answer", no_answer)
    graph.add_edge(START, "retrieve")
    graph.add_conditional_edges(
        "retrieve",
        should_generate,
        {
            "generate": "generate",
            "no_answer": "no_answer",
        },
    )
    graph.add_edge("generate", END)
    graph.add_edge("no_answer", END)
    return graph.compile()


def answer_question_with_graph(question: str) -> dict:
    app = build_graph()
    result = app.invoke(
        {
            "question": question,
            "documents": [],
            "context": "",
            "answer": "",
            "sources": [],
        }
    )
    return {
        "answer": result["answer"],
        "sources": result["sources"],
    }


if __name__ == "__main__":
    question = input("请输入问题: ")
    result = answer_question_with_graph(question)
    print("\n答案：")
    print(result["answer"])
    print("\n参考来源：")
    for index, source in enumerate(result["sources"], start=1):
        print(f"{index}. {source['filename']} (chunk {source['chunk_index']})")
