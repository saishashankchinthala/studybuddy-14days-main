import argparse
import sys

from studybuddy.chat import chat, new_history


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Chat with StudyBuddy.")
    parser.add_argument("--keep", type=int, default=10)
    args = parser.parse_args()

    history = new_history()
    while True:
        user_text = input("You: ")
        if user_text.strip().lower() in {"quit", "exit"}:
            break
        reply_text, history = chat(history, user_text, keep=args.keep)
        print(f"StudyBuddy: {reply_text}")


if __name__ == "__main__":
    main()
