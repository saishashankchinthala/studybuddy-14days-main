# Day 03 – Comparing Models

I skipped Ollama and compared two Groq cloud models, `openai/gpt-oss-120b` and `openai/gpt-oss-20b`, on 3 prompts at temperature 0, timing each answer.

| Prompt | Model | Time (s) | Quality (1-5) | Notes |
|---|---|---:|---:|---|
| What is generative AI? Answer in one line. | `openai/gpt-oss-120b` | 0.6 | 5 | Clear, accurate, and one line. |
| What is generative AI? Answer in one line. | `openai/gpt-oss-20b` | 0.4 | 5 | Clear, accurate, and one line. |
| Explain overfitting in 2 short lines. | `openai/gpt-oss-120b` | 0.5 | 3 | Correct, but too wordy and not in two short lines. |
| Explain overfitting in 2 short lines. | `openai/gpt-oss-20b` | 0.3 | 5 | Correct and formatted as two short lines. |
| A train goes 120 km in 2 hours, then 90 km in 1.5 hours. What is the average speed? | `openai/gpt-oss-120b` | 0.5 | 5 | Correctly calculates 210 km divided by 3.5 hours. |
| A train goes 120 km in 2 hours, then 90 km in 1.5 hours. What is the average speed? | `openai/gpt-oss-20b` | 0.4 | 5 | Correctly calculates 210 km divided by 3.5 hours. |
| Average | `openai/gpt-oss-120b` | 0.5 | 4.3 | Average of the three prompts; times rounded to one decimal. |
| Average | `openai/gpt-oss-20b` | 0.4 | 5.0 | Average of the three prompts; times rounded to one decimal. |

## What I noticed

- `openai/gpt-oss-20b` was faster on all three prompts.
- Both models got the train answer right; the smaller model followed the two-line format better.

## My pick for StudyBuddy

I would pick `openai/gpt-oss-20b`. It was faster in this run and scored well on accuracy and the requested formats.

## Code change

`get_llm()` now reads `LLM_PROVIDER` from `.env` (`groq` or `ollama`), so the rest of StudyBuddy does not need to know which one is used.
