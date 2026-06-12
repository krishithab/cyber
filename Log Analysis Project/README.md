# Cyber-Security Log Analysis Project

## Overview
This project is a Streamlit-based dashboard for analyzing cyber-security logs, specifically focused on detecting potential Red Team activity and visualizing authentication flows.

## Features
- **Folder-Based Data Loading**: Select any folder containing your log data.
- **Descriptive Visualizations**: View authentication heatmaps, top active users, and more.
- **Red Team Correlation**: Identify suspicious activity based on known compromise indicators.
- **Compromised User Journey**: Trace the activity of users after a potential compromise.

## Prerequisites
- Python 3.8+
- Recommended: A virtual environment (venv or conda)

## Installation
1.  **Install Dependencies**:
    Run the following command in your terminal to install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```

## Running the Application
1.  **Start the App**:
    Run the following command from the project root directory:
    ```bash
    streamlit run app.py
    ```

2.  **Load Data**:
    - When the app opens in your browser, look at the sidebar.
    - Enter the full path to your data folder (e.g., `C:\Users\YourName\Desktop\Log Analysis Project\data`) or use `.` if the data is in the current directory.
    - Click **Load Data**.

3.  **Navigate**:
    - Use the sidebar to switch between pages like "Visualizations" or "Clustering".

## Project Structure
- `app.py`: The main entry point and data loader.
- `pages/`: Contains the individual analysis pages.
- `data/`: Expected structure for log files:
    - `data/Auth/`: Authentication CSV logs.
    - `data/RedTeam/`: `redteam.csv` file.
