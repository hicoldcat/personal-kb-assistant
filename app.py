import streamlit as st

from config import settings
from src.qa import ask

# 职责：
# 展示网页界面
# 读取当前配置
# 接收用户问题
# 调用 ask()
# 展示答案和来源

# app.py 第一版功能
# 页面标题：个人知识库问答助手
# 侧边栏：显示模型、Embedding、向量库、数据目录、Collection
# 主区域：问题输入框
# 按钮：提交问题
# 结果区域：答案
# 来源区域：filename、chunk_index、source
# 提示区域：新增文档后运行 python ingest.py


def render_sidebar() -> None:
    st.sidebar.header("知识库配置")
    st.sidebar.write(f"模型提供方: {settings.llm_provider}")
    st.sidebar.write(f"聊天模型: {settings.ollama_chat_model}")
    st.sidebar.write(f"Embedding 模型: {settings.ollama_embedding_model}")
    st.sidebar.write(f"向量库: {settings.vectorstore_provider}")
    st.sidebar.write(f"Qdrant 路径: {settings.qdrant_path}")
    st.sidebar.write(f"Collection: {settings.qdrant_collection}")
    st.sidebar.write(f"知识库目录: {settings.data_dir}")
    st.sidebar.write(f"问答工作流: {settings.qa_workflow}")
    st.sidebar.info("新增或修改文档后，请先运行：python ingest.py")


def render_sources(sources: list[dict]) -> None:
    if not sources:
        st.write("无参考来源")
        return
    for index, source in enumerate(sources, start=1):
        filename = source.get("filename", "未知来源")
        chunk_index = source.get("chunk_index", "未知片段")
        source_path = source.get("source", "")
        preview = source.get("preview", "")

        with st.expander(f"{index}. {filename} - chunk {chunk_index}"):
            st.write(f"文件: {filename}")
            st.write(f"片段: {chunk_index}")

            if source_path:
                st.write(f"路径: {source_path}")

            if preview:
                st.markdown("**内容预览：**")
                st.write(preview)


def main() -> None:
    st.set_page_config(
        page_title="个人知识库问答助手",
        page_icon="📚",
        layout="wide",
    )
    render_sidebar()
    st.title("个人知识库问答助手")
    st.caption("基于 LangChain + Ollama + Qdrant 的本地 RAG 问答应用")
    question = st.text_area(
        "请输入你的问题",
        placeholder="例如：什么是 RAG？",
        height=120,
    )
    submit = st.button("提问", type="primary")
    if submit:
        if not question.strip():
            st.warning("请先输入问题")
            return
        with st.spinner("正在检索知识库并生成答案..."):
            try:
                result = ask(question.strip())
            except Exception as exc:
                st.error(f"发生错误: {exc}")
                return
        st.subheader("答案")
        st.write(result["answer"])
        st.subheader("参考来源")
        render_sources(result["sources"])


if __name__ == "__main__":
    main()
