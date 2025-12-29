import streamlit as st
import pandas as pd
from pathlib import Path

from src.db import init_db
from src.runner import run_batch

init_db()
Path("data").mkdir(exist_ok=True)

st.header("Run SERP (Upload CSV)")

col1, col2 = st.columns(2)
with col1:
    gl = st.text_input("Country (gl)", value="in")
with col2:
    hl = st.text_input("Language (hl)", value="en")

uploaded = st.file_uploader("Upload CSV (must contain a 'keyword' column)", type=["csv"])

if uploaded:
    df = pd.read_csv(uploaded)
    st.write("Preview:", df.head())

    if "keyword" not in df.columns:
        st.error("CSV must include a column named: keyword")
    else:
        kws = df["keyword"].astype(str).tolist()
        st.info(f"Keywords found: {len(kws)} (We will run only first 10)")

        if st.button("Start Scrape"):
            with st.spinner("Fetching SERP results..."):
                run_id, out_df = run_batch(kws, gl=gl.strip(), hl=hl.strip(), sleep_s=1.0)

            st.success(f"Done. Run ID: {run_id}")
            st.dataframe(out_df, use_container_width=True)

            export_path = Path("data") / f"serp_results_{run_id}.csv"
            out_df.to_csv(export_path, index=False)
            st.download_button(
                label="Download Results CSV",
                data=out_df.to_csv(index=False).encode("utf-8"),
                file_name=f"serp_results_{run_id}.csv",
                mime="text/csv"
            )
            st.caption(f"Saved locally: {export_path}")
# Footer
st.markdown(
    """
    <div style="text-align:center; color: gray; font-size: 13px; margin-top: 40px;">
        © Built By <strong>Pragnesh Shrimal</strong>
    </div>
    """,
    unsafe_allow_html=True
)