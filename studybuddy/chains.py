from studybuddy.schemas import FlashcardSet, QuizSet
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

from studybuddy.llm import get_llm

llm = get_llm()

explain_prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You explain topics to a {level} learner in under 120 words."),
        ("human", "Explain {topic}."),
    ]
)

# Explain a topic at the learner's chosen level.
explain_chain = explain_prompt | llm | StrOutputParser()

points_prompt = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)

# Explain a topic, then turn the explanation into three revision points.
study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)

summarise_chain = (
    ChatPromptTemplate.from_template(
        "Summarise for a beginner in 5 bullets:\n\n{text}"
    )
    | llm
    | StrOutputParser()
)


def summarise_docs(docs, max_chunks: int = 20) -> str:
    selected_docs = docs[:max_chunks]
    # Map each document to a summary, then reduce those summaries into one.
    summaries = summarise_chain.batch(
        [{"text": doc.page_content} for doc in selected_docs],
        config={"max_concurrency": 5},
    )
    return summarise_chain.invoke({"text": "\n\n".join(summaries)})


def make_flashcards(topic: str, n: int = 5) -> FlashcardSet:
    structured_llm = get_llm().with_structured_output(FlashcardSet)
    return structured_llm.invoke(f"Make {n} beginner flashcards about {topic}.")


def make_quiz(topic: str, n: int = 3) -> QuizSet:
    structured_llm = get_llm().with_structured_output(QuizSet)
    prompt = (
        f"Make {n} multiple-choice questions about {topic}. "
        "Each has exactly four options and one correct answer. "
        "Set correct_index to the zero-based index (0 to 3) of the correct option."
    )

    for _ in range(3):
        quiz = structured_llm.invoke(prompt)
        failed_checks = []
        for question_number, question in enumerate(quiz.questions, start=1):
            if len(question.options) != 4:
                failed_checks.append(
                    f"question {question_number} must have exactly 4 options"
                )
            if not 0 <= question.correct_index <= 3:
                failed_checks.append(
                    f"question {question_number} correct_index must be between 0 and 3"
                )
        if not failed_checks:
            return quiz

    raise ValueError("Quiz validation failed: " + "; ".join(failed_checks))
