from flask import Flask, render_template, request, jsonify
from main import train_and_evaluate, clean_text

app = Flask(__name__)

# Cache results and model
cached_results = None
model = None
vectorizer = None

# Store live predictions in memory
recent_predictions = []

def initialize_model():
    global cached_results, model, vectorizer
    if cached_results is None:
        print("Training model on startup...")
        results = train_and_evaluate()
        cached_results = {
            'accuracy': results['accuracy'],
            'report': results['report'],
            'results': results['results']
        }
        model = results['model']
        vectorizer = results['vectorizer']

@app.route('/')
def dashboard():
    initialize_model() # Ensure model is ready
    return render_template('dashboard.html', 
                           accuracy=round(cached_results['accuracy'] * 100, 2),
                           report=cached_results['report'],
                           live_data=reversed(recent_predictions)) # Show newest first

@app.route('/predict', methods=['POST'])
def predict():
    initialize_model()
    
    data = request.json
    text = data.get('text', '')
    app_name = data.get('app_name', 'Unknown App')
    
    # 🚨 Check for MacroDroid Configuration Error
    if text.strip() == "[notification_text]":
        result = {
            "text": "Error: MacroDroid not configured correctly.",
            "app_name": "System",
            "label": "Config Error",
            "confidence": 0
        }
        recent_predictions.append(result)
        return jsonify(result)
    
    cleaned_text = clean_text(text)
    vector = vectorizer.transform([cleaned_text])
    
    prediction = model.predict(vector)[0]
    # predict_proba returns [[prob_0, prob_1]]
    probability = model.predict_proba(vector)[0][prediction]
    
    label_map = {0: 'Safe', 1: 'Phishing'}
    result_label = label_map[prediction]
    
    result = {
        "text": text,
        "app_name": app_name,
        "label": result_label,
        "confidence": round(probability * 100, 2)
    }
    
    # Add to in-memory list
    recent_predictions.append(result)
    
    # Keep list size manageable
    if len(recent_predictions) > 50:
        recent_predictions.pop(0)

    print(f"Predicted: {text} -> {result_label} ({result['confidence']}%)")
    
    return jsonify(result)

if __name__ == '__main__':
    initialize_model() # Train immediately
    app.run(debug=True, port=5000)
