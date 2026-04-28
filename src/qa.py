from config import settings
from src.chains import answer_question
from src.graph import answer_question_with_graph


def ask(question: str) -> dict:
    if settings.qa_workflow == "graph":
        return answer_question_with_graph(question)
    return answer_question(question)
