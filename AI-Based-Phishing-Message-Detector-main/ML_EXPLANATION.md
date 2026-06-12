# Phishing Detection Algorithm Explained

This project uses a **Supervised Machine Learning** approach to detect phishing emails. Specifically, it uses **Logistic Regression** combined with **TF-IDF Vectorization**.

## 1. Data Preprocessing (`clean_text`)
Before the AI encounters the data, we clean it to remove noise that might confuse the model.
- **Lowercasing**: "Free" and "free" are treated as the same word.
- **URL Replacement**: Specific links (like `http://google.com`) are replaced with a generic placeholder `URL`. The model learns that *presence* of a URL is important, not necessarily the specific link.
- **Number Replacement**: numbers are replaced with `NUM`.
- **Special Character Removal**: Removes symbols to focus on the words.

## 2. Feature Extraction: TF-IDF
Computers can't read text; they need numbers. We use **TF-IDF (Term Frequency - Inverse Document Frequency)** to convert emails into numerical vectors.

### How it works:
- **TF (Term Frequency)**: Counts how often a word appears in an email. "Urgent" appearing 3 times gives a higher score than appearing once.
- **IDF (Inverse Document Frequency)**: Downweights words that appear everywhere (like "the", "a", "is") and boosts unique words (like "verify", "account", "suspended").
- **N-Grams (1,2)**: We look at single words ("account") AND pairs of words ("verify account"). This captures context better than just single words.

## 3. The Model: Logistic Regression
Despite the name "Regression," this is a **Classification** algorithm.

- **Why Logistic Regression?** It is simple, fast, and highly effective for text classification (binary classification: Safe vs. Phishing).
- **The Mechanism**: It calculates a weighted sum of the input features (words/n-grams).
    - Words like "winner", "update", "verify" might have high positive weights (indicating Phishing).
    - Words like "meeting", "project", "schedule" might have negative weights (indicating Safe).
- **The Output**: The sum is passed through a **Sigmoid Function** which squashes the result between 0 and 1.
    - Result > 0.5 → **Phishing**
    - Result ≤ 0.5 → **Safe**

## Summary Flow
1. **Input**: "Urgent! Verify your account."
2. **Clean**: "urgent verify your account"
3. **TF-IDF**: `[0.0, 0.4, 0.0, ... 0.8]` (Vector representation)
4. **Logistic Regression**: `Sigmoid(Wait_Matrix * Vector + Bias)`
5. **Output**: `0.95` (95% chance of being Phishing)
