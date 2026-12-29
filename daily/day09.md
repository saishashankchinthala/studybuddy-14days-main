# Day 09 – Chunking and Embeddings

## Why chunk

I split long documents into smaller pieces so a search can retrieve focused passages.
Chunks also keep the text sent to a model manageable.

## Chunk size and overlap

`RecursiveCharacterTextSplitter` breaks documents into chunks up to a chosen size, using natural text boundaries when it can.
Overlap repeats some text between neighboring chunks to preserve context across a split.

## Chunk size comparison

| Chunk size | Overlap | Number of chunks | Average length | % not ending at sentence end |
|---:|---:|---:|---:|---:|
| 300 | 60 | 142 | 247.48 characters | 73.94% |
| 1000 | 200 | 45 | 870.84 characters | 77.78% |
| 2000 | 400 | 23 | 1637.70 characters | 86.96% |

- Larger chunks produced fewer chunks and a higher average chunk length.
- The sentence-cut figure increased with chunk size in this run.
- This percentage is a simple heuristic: it only checks the final character for `.`, `!`, `?`, or a newline.

## My chosen chunk size

I would use 1000 characters with 200 characters of overlap. It gave me a middle ground: small chunks can make search more precise but provide little context, while large chunks provide more context but make search less precise.

## Embedding similarity

| Pair | Labels | Score | Group |
|---|---|---:|---|
| 1-2 | Topic-Topic | 0.3992 | topic-topic |
| 1-3 | Topic-Topic | 0.1261 | topic-topic |
| 1-4 | Topic-Unrelated | -0.0486 | topic-unrelated |
| 1-5 | Topic-Unrelated | 0.0060 | topic-unrelated |
| 1-6 | Topic-Unrelated | 0.0641 | topic-unrelated |
| 2-3 | Topic-Topic | 0.2405 | topic-topic |
| 2-4 | Topic-Unrelated | -0.0466 | topic-unrelated |
| 2-5 | Topic-Unrelated | -0.0265 | topic-unrelated |
| 2-6 | Topic-Unrelated | 0.0731 | topic-unrelated |
| 3-4 | Topic-Unrelated | -0.1061 | topic-unrelated |
| 3-5 | Topic-Unrelated | -0.0577 | topic-unrelated |
| 3-6 | Topic-Unrelated | 0.0110 | topic-unrelated |
| 4-5 | Unrelated-Unrelated | 0.1589 | unrelated-unrelated |
| 4-6 | Unrelated-Unrelated | 0.1486 | unrelated-unrelated |
| 5-6 | Unrelated-Unrelated | 0.1294 | unrelated-unrelated |

The average within-group score was 0.2005; the average cross-group score was -0.0146. Every topic-topic pair scored higher than every topic-unrelated pair.

## Most surprising pair

Pair 2-6 (neural network and train to Mumbai) had the highest cross-group score, 0.0731. They are still unrelated in this test, so this is a modest similarity rather than evidence that the sentences discuss the same subject.

## What I added

I added `studybuddy/kb.py` with `split_docs` and `get_embeddings`.
