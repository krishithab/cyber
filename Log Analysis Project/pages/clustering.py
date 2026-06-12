# # pages/clustering.py
# import streamlit as st

# def show_page(auth_df, redteam_df):
#     """Renders the placeholder page for log clustering."""
#     st.header("Phase 2: Log Clustering for Root Cause Analysis")
#     st.warning("🚧 This feature is under construction.")
#     st.info(
#         "**Goal:** To automatically group similar log messages into event templates. "
#         "This helps identify common event types and their frequencies."
#     )


# pages/clustering.py
# import streamlit as st
# import pandas as pd
# import glob
# import re
# import plotly.express as px
# from wordcloud import WordCloud
# import matplotlib.pyplot as plt

# @st.cache_data
# def load_auth_data():
#     """Loads and prepares all auth data."""
#     auth_file_pattern = 'data/Auth/data_a*.csv'
#     auth_file_list = glob.glob(auth_file_pattern)

#     if not auth_file_list:
#         return None

#     df_list = [pd.read_csv(f) for f in auth_file_list]
#     auth_df = pd.concat(df_list, ignore_index=True)
#     auth_df.columns = auth_df.columns.str.strip()
#     return auth_df

# def generate_log_template(log_message):
#     """Generates a generic template from a log message using regex."""
#     template = re.sub(r'U\d+', '*', str(log_message))
#     template = re.sub(r'C\d+', '*', template)
#     return template

# def show_page():
#     st.header("Phase 2: Log Clustering for Root Cause Analysis 🧩")
    
#     auth_df = load_auth_data()

#     if auth_df is None:
#         st.error("Authentication data not found.")
#         return

#     st.info(
#         "This page analyzes raw authentication logs to find common event patterns. "
#         "Clustering reduces millions of log entries into a few hundred unique templates."
#     )

#     sample_size = st.slider("Select sample size for analysis", 10000, 100000, 50000, 10000)
#     df_sample = auth_df.sample(n=min(len(auth_df), sample_size), random_state=42)

#     if st.button("Start Clustering Analysis"):
#         with st.spinner("Analyzing log templates... This may take a moment."):
#             # --- Clustering Logic ---
#             df_sample['log_message'] = (
#                 "Auth " + df_sample['auth_orient'] + 
#                 " for " + df_sample['dest_user_dom'] + 
#                 " on " + df_sample['dest_comp'] + 
#                 " from " + df_sample['src_comp'] + 
#                 " was a " + df_sample['status']
#             )
#             df_sample['template'] = df_sample['log_message'].apply(generate_log_template)
#             template_counts = df_sample['template'].value_counts()
            
#             # --- Display Results ---
#             st.subheader("Clustering Results")
            
#             col1, col2 = st.columns(2)
#             col1.metric("Total Log Entries Analyzed", f"{len(df_sample):,}")
#             col2.metric("Unique Event Templates Found", f"{len(template_counts):,}")
#             st.markdown("---")

#             # --- NEW VISUALIZATIONS ---
            
#             # Bar Chart of Top 15 Templates
#             st.subheader("Top 15 Most Frequent Event Templates")
#             st.bar_chart(template_counts.head(15))

#             col1, col2 = st.columns(2)
            
#             with col1:
#                 # Pie Chart showing proportion of top templates
#                 st.subheader("Proportion of Top 10 Templates")
#                 top_10_sum = template_counts.head(10).sum()
#                 others_sum = template_counts.iloc[10:].sum()
#                 pie_data = pd.DataFrame({
#                     'count': [top_10_sum, others_sum]
#                 }, index=['Top 10 Templates', 'All Other Templates'])
                
#                 fig_pie = px.pie(pie_data, values='count', names=pie_data.index, 
#                                  title='Top 10 vs. Others')
#                 st.plotly_chart(fig_pie, use_container_width=True)

#             with col2:
#                 # Word Cloud
#                 st.subheader("Most Common Words in Templates")
#                 text = " ".join(template for template in template_counts.index)
#                 wordcloud = WordCloud(
#                     width=400, 
#                     height=300, 
#                     background_color='white'
#                 ).generate(text)
                
#                 fig_wordcloud, ax = plt.subplots()
#                 ax.imshow(wordcloud, interpolation='bilinear')
#                 ax.axis('off')
#                 st.pyplot(fig_wordcloud)
            
#             st.success("Clustering analysis complete!")

# # Call the function to render the page
# show_page()






# pages/clustering.py
import streamlit as st
import pandas as pd
import re
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt

def generate_log_template(log_message):
    """Generates a generic template from a log message using regex."""
    template = re.sub(r'U\d+', '*', str(log_message))
    template = re.sub(r'C\d+', '*', template)
    return template

def show_page():
    st.header("Phase 2: Log Clustering for Root Cause Analysis 🧩")
    
    # --- Check if data exists in session state ---
    if 'auth_df' not in st.session_state:
        st.warning("Please load your data on the main page first.")
        return

    # --- Use the DataFrame from session state ---
    auth_df = st.session_state.auth_df

    st.info(
        "This page analyzes raw authentication logs to find common event patterns. "
        "Clustering reduces millions of log entries into a few hundred unique templates."
    )

    sample_size = st.slider("Select sample size for analysis", 10000, 100000, 50000, 10000)
    df_sample = auth_df.sample(n=min(len(auth_df), sample_size), random_state=42)

    if st.button("Start Clustering Analysis"):
        with st.spinner("Analyzing log templates... This may take a moment."):
            # --- Clustering Logic ---
            df_sample['log_message'] = (
                "Auth " + df_sample['auth_orient'] + 
                " for " + df_sample['dest_user_dom'] + 
                " on " + df_sample['dest_comp'] + 
                " from " + df_sample['src_comp'] + 
                " was a " + df_sample['status']
            )
            df_sample['template'] = df_sample['log_message'].apply(generate_log_template)
            template_counts = df_sample['template'].value_counts()
            
            # --- Display Results ---
            st.subheader("Clustering Results")
            
            col1, col2 = st.columns(2)
            col1.metric("Total Log Entries Analyzed", f"{len(df_sample):,}")
            col2.metric("Unique Event Templates Found", f"{len(template_counts):,}")
            st.markdown("---")

            # --- VISUALIZATIONS ---
            
            st.subheader("Top 15 Most Frequent Event Templates")
            st.bar_chart(template_counts.head(15))

            col1, col2 = st.columns(2)
            
            with col1:
                st.subheader("Proportion of Top 10 Templates")
                top_10_sum = template_counts.head(10).sum()
                others_sum = template_counts.iloc[10:].sum()
                pie_data = pd.DataFrame({
                    'count': [top_10_sum, others_sum]
                }, index=['Top 10 Templates', 'All Other Templates'])
                
                fig_pie = px.pie(pie_data, values='count', names=pie_data.index, 
                                 title='Top 10 vs. Others')
                st.plotly_chart(fig_pie, use_container_width=True)

            with col2:
                st.subheader("Most Common Words in Templates")
                text = " ".join(template for template in template_counts.index)
                wordcloud = WordCloud(
                    width=400, 
                    height=300, 
                    background_color='white'
                ).generate(text)
                
                fig_wordcloud, ax = plt.subplots()
                ax.imshow(wordcloud, interpolation='bilinear')
                ax.axis('off')
                st.pyplot(fig_wordcloud)
            
            st.success("Clustering analysis complete!")

# Call the function to render the page
show_page()