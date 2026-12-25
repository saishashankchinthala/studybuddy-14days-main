import sys

from studybuddy.chains import make_flashcards, make_quiz


def main() -> None:
    sys.stdout.reconfigure(errors="replace")
    topic = "machine learning basics"
    flashcards = make_flashcards(topic)
    for card in flashcards.cards:
        print(f"Q: {card.question}")
        print(f"A: {card.answer}")

    quiz = make_quiz(topic)
    score = 0
    for question_number, question in enumerate(quiz.questions, start=1):
        print(f"\n{question_number}. {question.question}")
        for option_number, option in enumerate(question.options, start=1):
            print(f"{option_number}. {option}")

        while True:
            answer = input("Your answer (1-4): ")
            try:
                selected_option = int(answer)
            except ValueError:
                print("Please enter a number from 1 to 4.")
                continue
            if not 1 <= selected_option <= 4:
                print("Please enter a number from 1 to 4.")
                continue
            break

        correct_option = question.correct_index + 1
        if selected_option == correct_option:
            print(f"Right! Correct option: {correct_option}. {question.options[question.correct_index]}")
            score += 1
        else:
            print(f"Wrong. Correct option: {correct_option}. {question.options[question.correct_index]}")

    print(f"\nScore: {score}/3")


if __name__ == "__main__":
    main()
