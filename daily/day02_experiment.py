from studybuddy import get_llm

QUESTION = "Explain what an LLM is in 3 short lines."

SYSTEMS = {
    "Patient teacher": "You are a patient teacher for absolute beginners.",
    "Strict examiner": "You are a strict examiner. Be formal and precise, and point out vague wording.",
    "Cricket friend": "You are a friend who explains everything using cricket examples.",
}

# Part A: same question, three system messages
llm = get_llm(temperature=0.3)
for name, system in SYSTEMS.items():
    reply = llm.invoke([("system", system), ("human", QUESTION)])
    print(f"\n=== {name} ===\n{reply.content}")

# Part B: one system message, temperature 0 vs 1, two runs each
print("\n##### TEMPERATURE TEST (cricket friend) #####")
for t in (0, 1):
    llm_t = get_llm(temperature=t)
    for run in (1, 2):
        reply = llm_t.invoke([("system", SYSTEMS["Cricket friend"]), ("human", QUESTION)])
        print(f"\n--- temperature={t}, run {run} ---\n{reply.content}")