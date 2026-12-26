import sys

from studybuddy.chat import chat, new_history

CONVERSATION = [
    "Hi, my name is Riya and my exam is on 15 January.",
    "Explain what a token is in one short paragraph.",
    "Now explain what a context window is.",
    "Give me one tip to revise better.",
    "What is my name and when is my exam?",
]


def run_conversation(keep: int) -> None:
    print(f"keep={keep}")
    history = new_history()

    for user_text in CONVERSATION:
        reply_text, history = chat(history, user_text, keep=keep)
        print(f"You: {user_text}")
        print(f"StudyBuddy: {reply_text}")
        print(f"History messages: {len(history)}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    run_conversation(keep=100)
    run_conversation(keep=4)
