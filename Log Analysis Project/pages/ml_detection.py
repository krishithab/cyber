import streamlit as st
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import LabelEncoder
import time

def show_page():
    st.header("Phase 2: Machine Learning for Anomaly Detection 🤖")
    
    # --- 1. Data Loading ---
    if 'auth_df' not in st.session_state or 'redteam_df' not in st.session_state:
        st.warning("Please load your data on the main page first.")
        return

    auth_df = st.session_state.auth_df
    redteam_df = st.session_state.redteam_df

    st.info(
        "**Goal:** Train an unsupervised Isolation Forest model to detect anomalous authentication events. "
        "The model learns 'normal' patterns and flags outliers."
    )

    # --- 2. Feature Engineering ---
    st.subheader("1. Feature Engineering & Preprocessing")
    
    # Select features for the model
    features = ['src_comp', 'dest_comp', 'auth_orient', 'status', 'hour', 'day_of_week']
    
    # Prepare data for training
    # Copy to avoid modifying original session state data
    try:
        model_df = auth_df[features].copy()
    except KeyError as e:
        st.error(f"Missing columns in data: {e}. Please ensure your CSV has the required columns.")
        return

    # Encode categorical variables
    encoders = {}
    for col in ['src_comp', 'dest_comp', 'auth_orient', 'status', 'day_of_week']:
        le = LabelEncoder()
        model_df[col] = le.fit_transform(model_df[col].astype(str))
        encoders[col] = le

    st.write("Data successfully encoded for Machine Learning.")
    st.dataframe(model_df.head(), use_container_width=True)

    # --- 3. Model Training ---
    st.subheader("2. Model Training")
    
    contamination = st.slider(
        "Contamination (Expected % of Anomalies)", 
        min_value=0.001, max_value=0.05, value=0.002, format="%.3f",
        help="The proportion of outliers in the data set. Adjustable based on expected threat level."
    )

    if st.button("Train Isolation Forest Model"):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        status_text.text("Initializing model...")
        time.sleep(1)
        
        # Initialize and train model
        clf = IsolationForest(
            contamination=contamination, 
            random_state=42, 
            n_jobs=-1
        )
        
        status_text.text("Fitting model to data (this may take a minute)...")
        start_time = time.time()
        model_df['anomaly_score'] = clf.fit_predict(model_df)
        end_time = time.time()
        
        progress_bar.progress(100)
        status_text.success(f"Model trained in {end_time - start_time:.2f} seconds!")

        # Process results
        # Isolation Forest: -1 for anomalies, 1 for normal
        model_df['is_anomaly'] = model_df['anomaly_score'].apply(lambda x: True if x == -1 else False)
        
        # Attach results back to a view of the original dataframe
        results_df = auth_df.copy()
        results_df['is_anomaly'] = model_df['is_anomaly']
        
        anomalies = results_df[results_df['is_anomaly'] == True]
        
        # --- 4. Results & Red Team Correlation ---
        st.subheader("3. Detection Results")
        
        col1, col2 = st.columns(2)
        col1.metric("Total Events Analyzed", f"{len(auth_df):,}")
        col2.metric("Anomalies Detected", f"{len(anomalies):,}")
        
        st.write("### Top Anomalous Events")
        st.dataframe(anomalies.head(50), use_container_width=True)
        
        # Correlation with Red Team
        st.subheader("4. Red Team Correlation (Truth vs. Prediction)")
        
        # Create a set of composite keys for fast lookup
        # (Assuming Red Team events align by time/user/src/dest)
        # However, RedTeam CSV structure might differ slightly.
        # Let's check for overlapping User/Time/Source as a heuristic.
        
        st.info("Checking if any detected anomalies match known Red Team activity...")
        
        # Simple heuristic check: Do detected anomalies contain known compromised users?
        red_team_users = set(redteam_df['user'].unique())
        detected_users = set(anomalies['dest_user_dom'].unique())
        
        caught_users = red_team_users.intersection(detected_users)
        
        col1, col2 = st.columns(2)
        col1.metric("Red Team Users in Dataset", len(red_team_users))
        col2.metric("Red Team Users Flagged by ML", len(caught_users))
        
        if caught_users:
            st.success(f"SUCCESS: The model successfully flagged activity involving {len(caught_users)} known compromised users!")
            st.write(f"Users detected: {', '.join(caught_users)}")
        else:
            st.warning("The model did not explicitly flag known Red Team users as anomalous. Try adjusting the contamination parameter.")


show_page()