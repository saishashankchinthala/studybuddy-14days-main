# 🤖 StudyBuddy – AI & Machine Learning Study Assistant

StudyBuddy will become an AI agent that helps me study Artificial Intelligence and Machine Learning. It will answer my questions from public learning material (Google's ML Crash Course, the scikit-learn guide and more), use tools, remember what I have studied, and quiz me, growing a little each day over the 14-Day AI Agent Challenge by Indian Data Club.

## Live app

[Open StudyBuddy](https://examstudybuddy.streamlit.app/)


## Run it

1. Create and activate a virtual environment.
2. Run `pip install -r requirements.txt`.
3. Copy `.env.example` to `.env` and add `GROQ_API_KEY`.
4. Run `streamlit run app.py`.

For the knowledge base experiments (Day 9 onward), install pip install -r requirements-kb.txt instead.

## 🎯 Goals

- Understand how AI agents work by building one.
- Answer questions using the study documents in `data/`.
- Explore LLMs, tools, memory and RAG.

## 📅 Progress

- [x] Day 01 – What is an AI agent? ([notes](daily/day01.md))
- [x] Day 02 - First LLM call with Langchain and Groq ([notes](daily/day02.md))
- [x] Day 03 - Comparing models ([notes](daily/day03.md))
- [X] Day 04 - Prompt templates and chains ([notes](daily/day04.md))
- [X] Day 05 - Flash card & interactive quiz ([notes](daily/day05.md))
- [X] Day 06 - Chatbot memory and testing ([notes](daily/day06.md))
- [x] Day 07 - Created Studybuddy app and deployed (URL in [notes](README.md))
- [x] Day 08 - Added summarize tools ([notes](daily/day08.md))
- [x] Day 09 - Splitting the chunks and cosine similarity. ([notes](daily/day09.md))
- [ ] Day 10
- [ ] Day 11
- [ ] Day 12
- [ ] Day 13
- [ ] Day 14

## 🛠️ Technologies

python, langchain fundamentals, prompt engineering.

## 👤 Author

Sai Shashank Chinthala – built as part of the 14-Day AI Agent Challenge by Indian Data Club and Codebasics.
