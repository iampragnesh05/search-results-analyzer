import streamlit as st
import pandas as pd
from src.db import init_db, list_runs, get_results

init_db()

st.header("History")

runs = list_runs()
if not runs:
    st.info("No runs yet.")
else:
    runs_df = pd.DataFrame(runs, columns=["run_id", "created_at", "gl", "hl", "keyword_count"])
    st.dataframe(runs_df, use_container_width=True)

    run_id = st.selectbox("Select a run_id", runs_df["run_id"].tolist())

    rows = get_results(run_id)
    res_df = pd.DataFrame(rows, columns=["keyword", "position", "title", "url", "domain", "snippet", "error"])
    st.subheader(f"Results: {run_id}")
    st.dataframe(res_df, use_container_width=True)

    st.download_button(
        label="Download selected run CSV",
        data=res_df.to_csv(index=False).encode("utf-8"),
        file_name=f"serp_results_{run_id}.csv",
        mime="text/csv"
    )
# Footer
st.markdown(
    """
    <div style="text-align:center; color: gray; font-size: 13px; margin-top: 40px;">
        © Built By <strong>Pragnesh Shrimal</strong>
    </div>
    """,
    unsafe_allow_html=True
)