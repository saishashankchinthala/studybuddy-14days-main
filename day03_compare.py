import time

from langchain_groq import ChatGroq

from studybuddy.llm import get_llm

models = {
    "groq-large": get_llm(temperature=0),
    "groq-small": ChatGroq(model="openai/gpt-oss-20b", temperature=0),
}
prompts = [
    "What is generative AI? Answer in one line.",
    "Explain overfitting in 2 short lines.",
    "A train goes 120 km in 2 hours, then 90 km in 1.5 hours. What is the average speed?",
]
for prompt in prompts:
    print(f"\nQ: {prompt}")
    for name, model in models.items():
        start = time.time()
        answer = model.invoke(prompt).content
        print(f"{name}: {time.time() - start:.1f}s -> {answer}")
