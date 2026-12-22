# Day 01 – What Is an AI Agent? AI vs ML vs DL vs GenAI 🤖

## 1. What is an AI agent?
An AI agent is an LLM that can use tools, make decisions and take steps to reach a goal, not just answer a question.

**Chatbot vs AI agent:** a chatbot replies, an agent acts. A chatbot tells me how to book a train ticket; an agent could search the trains, compare them and book one for me.

## 2. AI, ML, DL and GenAI (four circles, each inside the last)
> The drawing is in `images/day01-circles.jpg`

- **AI:** machines doing tasks that normally need human intelligence. Examples: Google Maps route suggestions, Siri.
- **ML (inside AI):** machines learning patterns from data instead of following fixed rules. Examples: Gmail spam filter, Netflix recommendations.
- **DL (inside ML):** ML that uses many-layered neural networks. Examples: face unlock, self-driving car vision.
- **GenAI (inside DL):** models that create new content such as text, images and code. Examples: ChatGPT, DALL·E.

The AI agent I build over the next 14 days sits on top of these circles.

## 3. What is an LLM?
A Large Language Model is trained on huge amounts of text. It predicts the next token (a small piece of a word), one token at a time, and that is how it writes full answers. Examples: GPT, Gemini, Claude, Llama.

## 4. How are LLMs trained?
1. **Pre-training:** learning language patterns from a huge amount of text.
2. **Instruction tuning:** learning to follow instructions and answer like an assistant.
3. **RLHF:** humans rate answers, and the model is adjusted toward the ones people prefer.

## 5. Tokens and context window
- **Token:** a small piece of text (a word or part of a word) that the model reads and writes.
- **Context window:** how much text the model can read at once.

## 6. Experiment: same prompt, twice
**Prompt:** "Give me a two line explanation on Gen AI"

- **Response 1:** said GenAI creates brand-new content (text, images, code, audio) instead of only analysing data, and explained that it works by learning patterns from massive datasets and predicting the most likely next word, pixel or note.
- **Response 2:** said GenAI learns patterns from existing data to create new content (text, code, images, audio, video) from prompts, and contrasted it with traditional AI, which mainly analyses data to classify or predict.

**What differed:** the idea was the same, but the wording was not. Response 1 explained *how* it works (predicting the next word, pixel or note). Response 2 explained *how it differs from traditional AI* and also listed video. Response 2 was also longer.

**Why:** the model picks each next token with some randomness, so the same prompt can give different wording each time.

## 7. Experiment: trying to catch a hallucination
**Attempt 1:** I asked about a conference at a small college, and told the chatbot "if you cannot verify, say so, do not guess". It was careful and admitted what it couldn't confirm. That instruction probably made it careful, so this was not a fair test.

**Attempt 2 prompt:** "Who is the principal of Suvidya High School?"

**Response (summary):** the chatbot said there is no single answer because several schools have similar names. For Suvidya High School in Karimnagar, Telangana, it found two directories that list different people:
- Naga Kalpana, listed as Head Teacher on `schools.org.in` (UDISE-based records)
- Mattathil Babu, listed as Principal on `aeroleads.com` (a business directory)

It also listed other schools with similar names in Mumbai.

**What I found:** I could not clearly prove the answer wrong. One name looked close to the real one but not exact, and the chatbot itself gave two different names for the same school.

**What I learned:** I did not catch a clear hallucination, but this is a warning sign. For a small, local fact the chatbot leaned on third-party directories that disagreed with each other, and a "Head Teacher" and a "Principal" may not even be the same role. A confident-sounding answer on a niche fact is only as good as its sources, so I should check the school's own website or ask someone who knows.

## 8. Brief history of LLMs
- **GPT-2 (2019):** showed strong text generation.
- **GPT-3 (2020):** much better language generation.
- **ChatGPT (2022):** made conversational AI widely accessible.
- **Llama (2023 onwards):** opened access to open-weight models.
- **Recent:** Gemini, Claude, Gemma and Mistral.

**Open models** (Llama, Gemma, Mistral) share their weights under specific licences. **Closed models** (GPT, Gemini, Claude) are used through controlled apps or APIs.

## 9. My project: StudyBuddy
StudyBuddy will help me study AI and Machine Learning. Topics: Python for AI, machine learning, deep learning, neural networks, Generative AI and LLMs. The study material goes in `data/` and I will use it on Day 8.

## 10. Resources
- [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course/)
- [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [Google Introduction to Machine Learning](https://developers.google.com/machine-learning/intro-to-ml/what-is-ml/)
- [Andrej Karpathy – Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g)

## 11. Key takeaways
- An agent acts toward a goal; a chatbot only replies.
- AI ⊃ ML ⊃ DL ⊃ GenAI, and an agent sits on top.
- An LLM predicts the next token, which is why the same prompt gives different wording.
- Models can sound sure about niche facts, so I verify with reliable sources.
