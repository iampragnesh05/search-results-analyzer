import streamlit as st
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Search Results Analyzer",
    layout="wide"
)

# App title & description
st.title("Search Results Analyzer")
st.markdown(
    """
    This application helps you **analyze search engine results** by uploading a list of keywords
    and fetching the **top organic results** using Google's Custom Search API.

    **What you can do:**
    - Upload a CSV file with keywords  
    - Fetch top 10 organic results per keyword  
    - View results in a structured table  
    - Export data for SEO analysis and learning purposes  

    > This tool is built purely for **learning and experimentation** with search data, APIs,
    and GUI-based data pipelines.
    """
)

st.divider()

# Footer
st.markdown(
    """
    <div style="text-align:center; color: gray; font-size: 13px; margin-top: 40px;">
        © Built By <strong>Pragnesh Shrimal</strong>
    </div>
    """,
    unsafe_allow_html=True
)
