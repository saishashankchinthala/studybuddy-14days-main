# Day 08 – Loaders and Summarisation

## Documents and metadata

| Source | Documents | First document's metadata |
|---|---:|---|
| `NIPS-2017-attention-is-all-you-need-Paper.pdf` | 11 | `title`: `Attention is All you Need`; `source`: `data\NIPS-2017-attention-is-all-you-need-Paper.pdf`; `page`: 0; `total_pages`: 11; `author`: Ashish Vaswani, Noam Shazeer, Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin |
| `https://en.wikipedia.org/wiki/Machine_learning` | 1 | `source`: URL above; `title`: `Machine learning - Wikipedia`; `language`: `en` |
| `ml-glossary.txt` | 1 | `source`: `data\ml-glossary.txt` |

## Stuff vs map-reduce

Stuff puts the selected text into one prompt and asks the model for one summary. Here I used only the web document's first 8,000 characters.

Map-reduce first summarizes each document, then combines those summaries and summarizes them again. I selected the first 20 PDF pages at most; this PDF had 11 pages.

## Results

### Web page stuff summary

> **Machine Learning in 5 Easy‑to‑Remember Points**
>
> - **What it is:** A branch of artificial intelligence that lets computers learn patterns from data instead of being programmed with explicit rules. Think of it as teaching a kid by showing many examples until they can make predictions on new ones.
>
> - **Main learning styles:**  
>   1. **Supervised learning** – the model is trained on labeled data (e.g., pictures with “cat” or “dog” tags).  
>   2. **Unsupervised learning** – the model finds hidden structure in unlabeled data (e.g., grouping similar customers).  
>   3. **Reinforcement learning** – an agent learns by trial‑and‑error, receiving rewards for good actions (e.g., a game‑playing AI).
>
> - **Common models you’ll hear about:**  
>   - **Decision trees & random forests** – flow‑chart‑like rules.  
>   - **Support‑vector machines & logistic regression** – linear methods for classification.  
>   - **Neural networks (deep learning)** – layered “brain‑like” structures that excel at images, speech, and text.
>
> - **Typical tasks:**  
>   - **Classification** (assigning categories, like spam vs. not‑spam).  
>   - **Regression** (predicting a number, like house prices).  
>   - **Clustering** (grouping similar items, like market segmentation).  
>   - **Dimensionality reduction** (compressing data while keeping important info).
>
> - **Why it matters & what to watch out for:**  
>   - **Power:** Enables everything from voice assistants to medical diagnosis and self‑driving cars.  
>   - **Pitfalls:** Models can overfit (memorize training data), be biased (reflect unfair patterns in data), and be hard to explain. Good practice includes validation, fairness checks, and keeping humans in the loop.

The stuff call took 1.08 seconds and used 8,000 characters.

### PDF map-reduce summary

No PDF summary was returned. Map-reduce selected 11 pages, but the Groq request failed with HTTP 429: token-per-minute limit 8,000; 6,952 tokens were used and the next request needed 1,387. The retry estimate was 2.54 seconds. No completed PDF summary or elapsed time was available.

## Comparison

The web call completed in 1.08 seconds, but map-reduce did not complete, so I cannot honestly compare their speeds or say which summary was more complete. They also summarize different documents, so completeness would not be a perfectly fair comparison.

## What I added to StudyBuddy

I added `studybuddy/loaders.py`, `summarise_chain`, `summarise_docs`, and the “Summarise my notes” button. I also added the Day 8 experiment and the ML glossary text file.
