# pages/5_Fingerprint_UEBA.py
# import streamlit as st
# import pandas as pd
# import glob

# @st.cache_data
# def load_auth_data():
#     """Loads and prepares all auth data."""
#     auth_file_pattern = 'data/Auth/data_a*.csv'
#     auth_file_list = glob.glob(auth_file_pattern)
#     if not auth_file_list: return None
#     auth_df = pd.concat((pd.read_csv(f) for f in auth_file_list), ignore_index=True)
#     auth_df.columns = auth_df.columns.str.strip()
#     return auth_df

# def show_page():
#     st.header("User and Entity Behavior Analytics (UEBA)")
#     st.info("Create a 'digital fingerprint' of a user's normal activity. In a full system, you would compare current activity against this baseline to find anomalies.")
    
#     auth_df = load_auth_data()
#     if auth_df is None:
#         st.error("Authentication data not found.")
#         return

#     # Get top 100 users for the dropdown
#     top_users = auth_df['dest_user_dom'].value_counts().head(100).index.tolist()
#     selected_user = st.selectbox("Select a User to Profile", top_users)

#     if selected_user:
#         # Filter for the selected user's successful activities
#         user_df = auth_df[(auth_df['dest_user_dom'] == selected_user) & (auth_df['status'] == 'Success')]
        
#         if not user_df.empty:
#             # --- Build the Fingerprint ---
#             total_logins = len(user_df)
#             unique_dest_comps = user_df['dest_comp'].nunique()
#             common_login_type = user_df['login_type'].mode()[0]
#             common_src_comp = user_df['src_comp'].mode()[0]
            
#             st.subheader(f"Digital Fingerprint for: {selected_user}")
            
#             col1, col2 = st.columns(2)
#             col1.metric("Total Successful Logins", f"{total_logins:,}")
#             col1.metric("Most Frequent Login Type", common_login_type)
#             col2.metric("Unique Destination Computers Accessed", f"{unique_dest_comps:,}")
#             col2.metric("Most Frequent Source Computer", common_src_comp)
            
#             st.subheader("Top 5 Computers Accessed by this User")
#             st.dataframe(user_df['dest_comp'].value_counts().head(5))
#         else:
#             st.warning("No successful login data found for this user.")

# # Call the function to render the page
# show_page()




# pages/5_Fingerprint_UEBA.py
import streamlit as st
import pandas as pd

def show_page():
    st.header("User and Entity Behavior Analytics (UEBA)")
    st.info("Create a 'digital fingerprint' of a user's normal activity. In a full system, you would compare current activity against this baseline to find anomalies.")
    
    # --- Check if data exists in session state ---
    if 'auth_df' not in st.session_state:
        st.warning("Please load your data on the main page first.")
        return

    # --- Use the DataFrame from session state ---
    auth_df = st.session_state.auth_df
    
    # Get top 100 users for the dropdown
    top_users = auth_df['dest_user_dom'].value_counts().head(100).index.tolist()
    selected_user = st.selectbox("Select a User to Profile", top_users)

    if selected_user:
        # Filter for the selected user's successful activities
        user_df = auth_df[(auth_df['dest_user_dom'] == selected_user) & (auth_df['status'] == 'Success')]
        
        if not user_df.empty:
            # --- Build the Fingerprint ---
            total_logins = len(user_df)
            unique_dest_comps = user_df['dest_comp'].nunique()
            common_logon_type = user_df['login_type'].mode()[0]
            common_src_comp = user_df['src_comp'].mode()[0]
            
            st.subheader(f"Digital Fingerprint for: {selected_user}")
            
            col1, col2 = st.columns(2)
            col1.metric("Total Successful Logins", f"{total_logins:,}")
            col1.metric("Most Frequent Logon Type", common_logon_type)
            col2.metric("Unique Destination Computers Accessed", f"{unique_dest_comps:,}")
            col2.metric("Most Frequent Source Computer", common_src_comp)
            
            st.subheader("Top 5 Computers Accessed by this User")
            st.dataframe(user_df['dest_comp'].value_counts().head(5))
        else:
            st.warning("No successful login data found for this user.")

# Call the function to render the page
show_page()