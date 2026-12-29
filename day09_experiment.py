from itertools import combinations
import sys

import numpy as np

from studybuddy.kb import get_embeddings, split_docs
from studybuddy.loaders import load_all


SENTENCES = [
    ("Topic", "Overfitting happens when a model memorises its training data."),
    ("Topic", "A neural network learns patterns from many examples."),
    ("Topic", "Embeddings turn text into lists of numbers."),
    ("Unrelated", "The cricket match was delayed by rain."),
    ("Unrelated", "Add two spoons of sugar to the tea."),
    ("Unrelated", "The train to Mumbai leaves at six."),
]


def ends_at_sentence_boundary(text: str) -> bool:
    """Check whether a chunk ends in punctuation or a newline."""
    return text.rstrip(" \t\r").endswith((".", "!", "?", "\n"))


def print_chunk_comparison() -> None:
    docs = load_all("data")
    for chunk_size, chunk_overlap in ((300, 60), (1000, 200), (2000, 400)):
        chunks = split_docs(
            docs,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
        average_length = (
            sum(len(chunk.page_content) for chunk in chunks) / len(chunks)
            if chunks
            else 0
        )
        unfinished = sum(
            not ends_at_sentence_boundary(chunk.page_content) for chunk in chunks
        )
        percentage = unfinished / len(chunks) * 100 if chunks else 0
        print(
            f"\nChunk size {chunk_size}, overlap {chunk_overlap}: "
            f"{len(chunks)} chunks, average length {average_length:.2f} "
            f"characters, {percentage:.2f}% not ending at sentence end"
        )
        if chunks:
            for index in (0, len(chunks) - 1):
                print(
                    f"Example chunk {index + 1} last 80 characters: "
                    f"{chunks[index].page_content[-80:]!r}"
                )


def print_embedding_comparison() -> None:
    embeddings = np.asarray(
        get_embeddings().embed_documents(
            [sentence for _, sentence in SENTENCES]
        )
    )
    grouped_scores = {
        "topic-topic": [],
        "unrelated-unrelated": [],
        "topic-unrelated": [],
    }
    pairs = []

    for first, second in combinations(range(len(SENTENCES)), 2):
        first_label, _ = SENTENCES[first]
        second_label, _ = SENTENCES[second]
        if first_label == second_label == "Topic":
            category = "topic-topic"
        elif first_label == second_label == "Unrelated":
            category = "unrelated-unrelated"
        else:
            category = "topic-unrelated"
        score = float(
            np.dot(embeddings[first], embeddings[second])
            / (np.linalg.norm(embeddings[first]) * np.linalg.norm(embeddings[second]))
        )
        grouped_scores[category].append(score)
        pairs.append((first, second, first_label, second_label, score, category))

    print("\nEmbedding cosine similarities:")
    print("Pair | Labels | Score | Group")
    for first, second, first_label, second_label, score, category in pairs:
        print(
            f"{first + 1}-{second + 1} | "
            f"{first_label}-{second_label} | {score:.4f} | {category}"
        )

    within_scores = grouped_scores["topic-topic"] + grouped_scores[
        "unrelated-unrelated"
    ]
    cross_scores = grouped_scores["topic-unrelated"]
    every_topic_pair_higher = min(grouped_scores["topic-topic"]) > max(cross_scores)
    surprising_pair = max(
        (pair for pair in pairs if pair[5] == "topic-unrelated"),
        key=lambda pair: pair[4],
    )
    print(f"\nAverage within-group score: {np.mean(within_scores):.4f}")
    print(f"Average cross-group score: {np.mean(cross_scores):.4f}")
    print(
        "Every topic-topic pair scores higher than every topic-unrelated pair: "
        f"{every_topic_pair_higher}"
    )
    print(
        "Most surprising pair (highest-scoring cross-group pair): "
        f"{surprising_pair[0] + 1}-{surprising_pair[1] + 1} "
        f"({surprising_pair[2]}-{surprising_pair[3]}), "
        f"score {surprising_pair[4]:.4f}"
    )


def main() -> None:
    sys.stdout.reconfigure(errors="backslashreplace")
    print_chunk_comparison()
    print_embedding_comparison()


if __name__ == "__main__":
    main()
