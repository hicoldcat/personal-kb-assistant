from src.chains import answer_question

# cli.py 应该做什么
# 1. 导入 answer_question
# 2. 循环接收用户输入
# 3. 跳过空输入
# 4. 支持退出命令
# 5. 打印答案
# 6. 打印参考来源
# 7. 捕获异常，避免程序直接崩溃


def print_sources(sources: list[dict]) -> None:
    if not sources:
        print("无")
        return

    for index, source in enumerate(sources, start=1):
        print(f"{index}. {source['filename']} " f"(chunk {source['chunk_index']})")


def main():
    print("个人知识库问答助手")
    print("输入 exit / quit / q 退出")

    while True:
        question = input("\n请输入问题: ").strip()
        if not question:
            continue
        if question.lower() in {"exit", "quit", "q"}:
            print("已退出")
            break
        try:
            result = answer_question(question)
        except Exception as exc:
            print(f"发生错误: {exc}")
            continue
        print("\n答案：")
        print(result["answer"])
        print("\n参考来源：")
        print_sources(result["sources"])


if __name__ == "__main__":
    main()
