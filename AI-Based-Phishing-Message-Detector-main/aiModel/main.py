import pandas as pd
import re
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

def clean_text(text):
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r"http\S+", " URL ", text)
    text = re.sub(r"\d+", " NUM ", text)
    text = re.sub(r"[^a-z\s]", " ", text)
    return text.strip()

def train_and_evaluate():
    """
    Loads data, trains the model, and returns specific results for the dashboard.
    """
    print("Loading dataset...")
    df = pd.read_csv("Phishing_Email.csv")

    df = df.rename(columns={
        df.columns[1]: 'text',
        df.columns[2]: 'label'
    })

    df['label'] = df['label'].map({
        'Safe Email': 0,
        'Phishing Email': 1
    })

    df = df.dropna(subset=['text', 'label'])
    
    # Clean text
    df['clean_text'] = df['text'].apply(clean_text)

    X = df['clean_text']
    y = df['label']

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    vectorizer = TfidfVectorizer(
        max_features=6000,
        ngram_range=(1,2),
        stop_words='english'
    )

    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)

    print("Training model...")
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train_vec, y_train)

    y_pred = model.predict(X_test_vec)
    
    accuracy = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, output_dict=True)

    # Create a results DataFrame for visualization
    results_df = pd.DataFrame({
        'Email Text': X_test, # Original text (or close to it)
        'Actual Label': y_test,
        'Predicted Label': y_pred
    })
    
    # Map back to readable string labels for display
    label_map = {0: 'Safe', 1: 'Phishing'}
    results_df['Actual Label'] = results_df['Actual Label'].map(label_map)
    results_df['Predicted Label'] = results_df['Predicted Label'].map(label_map)
    results_df['Match'] = results_df['Actual Label'] == results_df['Predicted Label']

    return {
        'accuracy': accuracy,
        'report': report,
        'results': results_df.head(100).to_dict(orient='records'), # Return top 100 for display
        'model': model,
        'vectorizer': vectorizer
    }

if __name__ == "__main__":
    # Retain original script behavior
    results = train_and_evaluate()
    print(f"Accuracy: {results['accuracy']}")
    print("Top 5 Results:")
    print(pd.DataFrame(results['results']).head())
