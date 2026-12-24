import sys

from studybuddy.chains import explain_chain, study_chain

sys.stdout.reconfigure(encoding="utf-8")

print(explain_chain.invoke({"level": "school", "topic": "embeddings"}))

topics = ["overfitting", "embeddings", "context window"]
results = study_chain.batch(
    [{"level": "college", "topic": topic} for topic in topics]
)

for index, (topic, result) in enumerate(zip(topics, results)):
    if index:
        print("---")
    print(topic)
    print(result)
