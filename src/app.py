"""Streamlit entry point for bank marketing prediction app."""

import streamlit as st

pg = st.navigation(
    [
        st.Page("pages/analysis.py", title="数据分析", icon="📊"),
        st.Page("pages/prediction.py", title="在线预测", icon="🔮"),
    ]
)
pg.run()
