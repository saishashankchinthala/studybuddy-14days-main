# Day 04 – Prompt Templates and Chains

## What I built

I built `explain_chain` in `studybuddy/chains.py` to turn a topic and level into an explanation.
I built `study_chain` to pass that explanation into a second prompt and return 3 revision points.

## How the chain works

topic + level -> explain prompt -> LLM -> parser -> explanation -> revision prompt -> LLM -> parser -> 3 revision points

## Results

### Embeddings (school level)

**Embeddings are a way to turn words, pictures, or other data into lists of numbers that a computer can understand.**  

Imagine each word as a point in a huge, invisible room. Similar words (like “cat” and “kitten”) are placed close together, while unrelated words (like “cat” and “rocket”) are far apart. The coordinates of each point are the *embedding*—a short list of numbers (often 50‑300 numbers long).  

A computer learns these coordinates by looking at lots of examples and adjusting them so that patterns it sees (e.g., words that appear together) end up near each other. Once we have embeddings, the computer can compare meanings, find synonyms, translate languages, or even recognize images, all by doing simple math with those number lists.

### Overfitting

- **What it is:** Overfitting = model memorizes training noise/quirks instead of the true pattern, so it excels on training data but fails on new data.  
- **Symptoms:** Very low training error **and** much higher validation/test error.  
- **Prevention:** Use cross‑validation, simpler models, regularization (L1/L2, dropout), or add more data to force genuine learning.

### Embeddings

- **Purpose:** Replace huge, sparse representations (e.g., one‑hot vectors) with compact, dense vectors so that similar items lie close together in a continuous space.  
- **How they’re learned:** Train a neural model (Word2Vec, GloVe, transformer, etc.) to predict context or reconstruct data; the model’s weight matrix becomes the item embeddings, encoding semantic relationships (e.g., king – man + woman ≈ queen).  
- **Key uses:** Feed the embeddings into downstream tasks—text classification, recommendation, clustering, similarity search, and transfer learning—where preserving similarity enables efficient, effective learning.

### Context window

- **What it is:** The context window is the chunk of text (tokens) a language model can “see” at once – its short‑term memory; anything outside is ignored.  
- **Size & impact:** Measured in tokens (≈ words). Early models: 512‑1 k; modern ones: 8 k, 32 k, up to 100 k. Exceeding the limit forces truncation or sliding, which can drop important info and hurt answer quality.  
- **How to manage:** Keep the most relevant material toward the end of the prompt and use summarisation or chunking to stay within the token limit.

## What I noticed

- The explanation from the first chain becomes the input to the revision-points prompt.
- `.batch()` runs the chain for all three topic inputs.

## Workflow vs agent

In a workflow I decide the steps in code, while in an agent the model decides the steps itself.
