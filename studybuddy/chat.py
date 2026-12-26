from langchain_core.messages import BaseMessage, HumanMessage, SystemMessage

from studybuddy.llm import get_llm

PERSONA = (
    "StudyBuddy is a friendly study helper for beginners learning AI and ML. "
    "Encourage the learner. End every explanation with one short "
    "check-your-understanding question. Keep answers short and simple. Do not "
    'invent facts; say "I\'m not sure" instead. Do not do graded homework or '
    "exams for the learner; only help them understand."
)

llm = get_llm()


def new_history() -> list[BaseMessage]:
    return [SystemMessage(content=PERSONA)]


def trim_history(history: list[BaseMessage], keep: int = 10) -> list[BaseMessage]:
    if len(history) <= keep + 1:
        return history
    # Keep the system message and the most recent conversational messages.
    return [history[0]] + history[-keep:]


def chat(
    history: list[BaseMessage], user_text: str, keep: int = 10
) -> tuple[str, list[BaseMessage]]:
    history.append(HumanMessage(content=user_text))
    reply = llm.invoke(history)
    history.append(reply)
    updated_history = trim_history(history, keep=keep)
    return str(reply.content), updated_history
