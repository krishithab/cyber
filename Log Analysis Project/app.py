import streamlit as st
import pandas as pd
import os
import glob

# --- Page Configuration ---
st.set_page_config(
    page_title="Folder-Based Log Analyzer",
    layout="wide",
)

st.title("Cyber-Security Log Analyzer 🛡️")

# --- Sidebar for Folder Path Input ---
with st.sidebar:
    st.header("Data Source")
    # Use a text input to get the folder path from the user
    # Default to current directory if not specified
    user_input = st.text_input("Enter the path to your data folder (or a file within it)", value=".")

    if st.button("Load Data"):
        if user_input:
            path_to_check = user_input
            
            # 1. Handle if user inputs a file path -> use directory
            if os.path.isfile(path_to_check):
                path_to_check = os.path.dirname(path_to_check)
            
            # 2. Logic to find the 'root' of the data
            # Case A: User is in 'data' (has Auth/RedTeam) -> use as is
            # Case B: User is in project root (has data/Auth) -> append 'data'
            # Case C: User is inside 'Auth' or 'RedTeam' -> go up one level
            
            if os.path.exists(os.path.join(path_to_check, 'Auth')):
                data_root = path_to_check
            elif os.path.exists(os.path.join(path_to_check, 'data', 'Auth')):
                data_root = os.path.join(path_to_check, 'data')
            elif os.path.basename(path_to_check) in ['Auth', 'RedTeam'] or os.path.basename(path_to_check) == 'data':
                 # Try going up once or twice
                 parent = os.path.dirname(path_to_check)
                 if os.path.exists(os.path.join(parent, 'Auth')):
                     data_root = parent
                 elif os.path.exists(os.path.join(parent, 'data', 'Auth')):
                     data_root = os.path.join(parent, 'data')
                 else:
                     data_root = path_to_check # Fallback
            else:
                 data_root = path_to_check # Fallback

            with st.spinner(f"Searching for data in: {data_root}..."):
                # --- Construct paths to the sub-folders and files ---
                auth_path_pattern = os.path.join(data_root, 'Auth', '*.csv')
                redteam_path = os.path.join(data_root, 'RedTeam', 'redteam.csv')

                # Find all authentication files
                auth_files = glob.glob(auth_path_pattern)

                # Check if files exist
                if not auth_files or not os.path.exists(redteam_path):
                    st.error(f"Error: Could not find 'Auth' folder with CSVs or 'RedTeam/redteam.csv' in '{data_root}'.\n\nPlease ensure your folder structure looks like:\n- data/\n  - Auth/ (contains .csv files)\n  - RedTeam/ (contains redteam.csv)")
                else:
                    try:
                        # Load and process Auth data
                        auth_df_list = [pd.read_csv(file) for file in auth_files]
                        auth_df = pd.concat(auth_df_list, ignore_index=True)
                        auth_df.columns = auth_df.columns.str.strip()
                        auth_df['timestamp'] = pd.to_datetime(auth_df['time'], unit='s')
                        auth_df['day_of_week'] = auth_df['timestamp'].dt.day_name()
                        auth_df['hour'] = auth_df['timestamp'].dt.hour
                        
                        # Load Red Team data
                        redteam_df = pd.read_csv(redteam_path)
                        redteam_df.columns = redteam_df.columns.str.strip()

                        # Store DataFrames in session state
                        st.session_state.auth_df = auth_df
                        st.session_state.redteam_df = redteam_df
                        
                        st.success(f"Data loaded successfully from {data_root}!")
                    except Exception as e:
                        st.error(f"An error occurred while loading data: {e}")
        else:
            st.error("Please enter a valid path.")

# --- Main Page Content ---
st.info("Enter the path to your data folder (or the root project folder) in the sidebar and click 'Load Data'.")

if 'auth_df' in st.session_state:
    st.subheader("Authentication Data Preview")
    st.dataframe(st.session_state.auth_df.head())