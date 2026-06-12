import streamlit as st
import pandas as pd
import plotly.express as px

def style_log_entry(row, compromise_time):
    """Applies color coding to the user journey log entries."""
    if row['status'] == 'Failure':
        return ['background-color: #ffcccc'] * len(row)
    if row['time'] == compromise_time:
        return ['background-color: #ffeb99'] * len(row)
    if row['status'] == 'Success' and row['time'] > compromise_time:
        return ['background-color: #ccffcc'] * len(row)
    return [''] * len(row)

def show_page():
    st.header("Phase 1: Advanced Analytics & Visualizations")

    if 'auth_df' not in st.session_state or 'redteam_df' not in st.session_state:
        st.warning("Please load your data on the main page first.")
        return

    auth_df = st.session_state.auth_df
    redteam_df = st.session_state.redteam_df
    
    # --- Interactive Filters ---
    st.sidebar.header("Interactive Filters")
    top_100_comps = auth_df['src_comp'].value_counts().head(100).index.tolist()
    selected_comp = st.sidebar.selectbox("Filter by Source Computer", ["All"] + top_100_comps)

    if selected_comp != "All":
        auth_df_filtered = auth_df[auth_df['src_comp'] == selected_comp].copy()
    else:
        auth_df_filtered = auth_df.copy()

    # --- Page Content ---
    st.subheader("High-Level Overview")
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Auth Events (in selection)", f"{len(auth_df_filtered):,}")
    col2.metric("Total Failed Logins (in selection)", f"{auth_df_filtered[auth_df_filtered['status'] == 'Failure'].shape[0]:,}")
    col3.metric("Known Red Team Events", f"{len(redteam_df):,}")
    st.markdown("---")

    # --- Activity Heatmap ---
    st.subheader("Authentication Activity Heatmap")
    heatmap_data = auth_df_filtered.pivot_table(index='day_of_week', columns='hour', values='time', aggfunc='count').fillna(0)
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    heatmap_data = heatmap_data.reindex(day_order)
    fig = px.imshow(heatmap_data, labels=dict(x="Hour of Day", y="Day of Week", color="Event Count"))
    st.plotly_chart(fig, use_container_width=True)
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("Top Attacker Staging Grounds")
        st.info("Source computers most frequently used in Red Team attacks.")
        staging_grounds = redteam_df['src_comp'].value_counts().head(10)
        st.bar_chart(staging_grounds)

    with col2:
        st.subheader("Compromised User Journey")
        st.info("Select a known compromised user to trace their activity.")
        compromised_users = redteam_df['user'].unique()
        selected_user = st.selectbox("Select a Compromised User", compromised_users)

        if selected_user:
            user_journey_df = auth_df[auth_df['dest_user_dom'] == selected_user].sort_values('time')
            
            # --- ADDED ROBUSTNESS CHECK ---
            if user_journey_df.empty:
                st.warning(f"No authentication events found for user {selected_user} in the loaded data.")
            else:
                compromise_event = redteam_df[redteam_df['user'] == selected_user].iloc[0]
                compromise_time = compromise_event['time']
                
                st.write(f"Displaying journey for **{selected_user}**. Compromise at time: **{compromise_time}**.")
                
                styled_df = user_journey_df.style.apply(style_log_entry, compromise_time=compromise_time, axis=1)
                st.dataframe(styled_df, use_container_width=True)

# Call the function to render the page
show_page()