# Day 05 – Structured Output

## What I built

I added four Pydantic models in `studybuddy/schemas.py`.
I added `make_flashcards` and `make_quiz` in `studybuddy/chains.py`, plus `day05_quiz.py`.

## Why structured output

Free text can break code because its structure is unpredictable.
Pydantic defines fixed fields, and `with_structured_output` returns the object.

## Flashcards

1. **Q:** What is the primary goal of supervised learning?
   **A:** To learn a mapping from inputs to outputs using labeled training data.
2. **Q:** Name two common types of machine learning algorithms.
   **A:** Decision trees and linear regression.
3. **Q:** What does the term 'overfitting' refer to?
   **A:** When a model learns the training data too well, capturing noise and performing poorly on new data.
4. **Q:** What is a feature in the context of machine learning?
   **A:** An individual measurable property or characteristic used as input for a model.
5. **Q:** What is the purpose of a validation set?
   **A:** To tune hyperparameters and assess model performance without using the test data.

## Quiz

1. **Which of the following is a type of supervised learning algorithm?**
   - K-means clustering
   - Principal Component Analysis
   - **Linear Regression (correct)**
   - Apriori algorithm
2. **In the bias?variance tradeoff, high bias typically leads to:**
   - Overfitting the training data
   - **Underfitting the training data (correct)**
   - Perfect generalization
   - Increased model complexity
3. **What is the purpose of a validation set in model development?**
   - To train the model parameters
   - To evaluate final model performance on unseen data
   - **To tune hyperparameters and prevent overfitting (correct)**
   - To store the model after training

## Validation

`make_quiz` checks that each `correct_index` is between 0 and 3 and each question has exactly four options.
If a check fails, it retries the model call up to two additional times, then raises `ValueError`.

## Did the model make a mistake?

I found an overstatement in the third marked quiz answer: a validation set can help tune hyperparameters and reduce overfitting, but it does not guarantee that overfitting will be prevented.
