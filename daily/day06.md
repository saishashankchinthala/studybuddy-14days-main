# Day 06 – Chat History and Memory

## What I built

I added `studybuddy/chat.py` with the persona, `trim_history`, and `chat`.
I added `day06_chat.py` for terminal chat and `day06_memory_test.py` to compare two history limits.

## Why history is sent every time

LLMs are stateless.
Every call starts from zero, so I send the full message list.

## Why history gets expensive

More history means more tokens in each call.
More tokens can make replies slower and hit the context window.

## StudyBuddy's persona

- I made StudyBuddy friendly and encouraging for beginners learning AI and ML.
- I ask for short, simple explanations that end with one check-your-understanding question.
- I tell StudyBuddy not to invent facts, to say "I'm not sure," and to help learners understand instead of doing graded homework or exams.

## Before trimming (keep=100)

For the final question, StudyBuddy answered: "Your name is Riya, and your exam is on 15 January."

## After trimming (keep=4)

For the final question, StudyBuddy answered: "I'm not sure—I don't have that information."
The name and exam date fell out after turn 3: each turn adds two messages, and the five-message history is the system message plus the last four messages (the last two turns). Turn 4 was the first turn sent without turn 1's details.

## What I noticed

- I saw the `keep=100` history grow to 11 messages after five turns.
- I saw `keep=4` stay at five total messages and lose the details I shared in turn 1.
