from langchain_core.prompts import ChatPromptTemplate

# prompts.py 的作用是集中管理提示词。
# 后面 chains.py 会把这些模块串起来：
# retriever.py 检索上下文
# prompts.py 生成提示词
# llms.py 调用 qwen3.5:9b
# chains.py 组合完整问答流程

QA_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """你是一个个人知识库问答助手。

请严格根据用户提供的知识库上下文回答问题。

要求：
1. 如果上下文中有答案，请基于上下文回答。
2. 如果上下文中没有答案，请回答：我在知识库中没有找到相关信息。
3. 不要编造知识库中不存在的内容。
4. 回答要简洁、准确。
5. 使用中文回答。""",
        ),
        (
            "human",
            """知识库上下文：

{context}

用户问题：

{question}""",
        ),
    ]
)


if __name__ == "__main__":
    prompt_value = QA_PROMPT.invoke(
        {
            "context": "RAG 是检索增强生成。",
            "question": "什么是 RAG？",
        }
    )
    print(prompt_value)
