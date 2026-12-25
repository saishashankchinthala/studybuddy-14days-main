from pydantic import BaseModel, Field


class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A one-line answer")


class FlashcardSet(BaseModel):
    topic: str = Field(description="The topic covered by the flashcards")
    cards: list[Flashcard] = Field(description="The flashcards for the topic")


class QuizQuestion(BaseModel):
    question: str = Field(description="The quiz question")
    options: list[str] = Field(description="Exactly four answer options")
    correct_index: int = Field(description="Index 0 to 3 of the correct option")


class QuizSet(BaseModel):
    topic: str = Field(description="The topic covered by the quiz")
    questions: list[QuizQuestion] = Field(description="The quiz questions for the topic")
