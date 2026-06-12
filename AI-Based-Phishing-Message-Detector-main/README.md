# AI-Based Phishing Message Detector

This project consists of a Node.js backend server for receiving notifications and a Python-based AI model for detecting phishing attempts.

## Prerequisites

- Node.js (v14 or higher)
- Python (v3.8 or higher)

## 1. Setting up the Backend (Node.js)

The backend server receives messages (e.g., from a mobile device via Ngrok) and logs them.

### specific steps:

1.  Open a terminal in the project root directory.
2.  Install the dependencies:
    ```bash
    npm install
    ```
3.  Start the server:
    ```bash
    npm start
    ```
    The server will start running on `http://localhost:3000`.

## 2. Setting up the AI Model (Python)

The AI model is located in the `aiModel` directory. It trains a Logistic Regression model on a dataset of phishing emails.

### specific steps:

1.  Navigate to the `aiModel` directory:
    ```bash
    cd aiModel
    ```
2.  Install the required Python libraries:
    ```bash
    pip install pandas scikit-learn
    ```
3.  Run the training script:
    ```bash
    python main.py
    ```
    This script will:
    - Load the `Phishing_Email.csv` dataset.
    - Clean and preprocess the text.
    - Train a Logistic Regression model.
    - Output the accuracy and classification report.

## Integration (Future Steps)

Currently, the Node.js server acts as a receiver. To fully integrate the system, you will need to:
1.  Connect the Node.js server to the Python script (e.g., via a child process or a Flask API wrapper for the Python model).
2.  Send received messages from the Node.js server to the trained model for prediction.
