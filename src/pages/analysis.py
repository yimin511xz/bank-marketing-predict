"""Data analysis page: overview, distributions, correlation."""

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from src.data_loader import load_data
from src.model_trainer import CATEGORICAL_COLS, NUMERIC_COLS

st.set_page_config(page_title="数据分析", layout="wide")
st.title("银行营销数据分析")

df = load_data("train")


def _missing_summary(data: pd.DataFrame) -> pd.DataFrame:
    missing = data.isnull().sum()
    pct = (missing / len(data) * 100).round(2)
    return pd.DataFrame({"缺失数": missing, "缺失率(%)": pct}).query("缺失数 > 0")


# ---- Section 1: Data Overview ----
st.header("数据概览")
col1, col2, col3 = st.columns(3)
col1.metric("总行数", f"{len(df):,}")
col2.metric("总列数", len(df.columns))
col3.metric("缺失列数", df.isnull().any().sum())

missing_df = _missing_summary(df)
if not missing_df.empty:
    st.subheader("缺失值统计")
    st.dataframe(missing_df, use_container_width=True)
else:
    st.success("无缺失值")

# ---- Section 2: Raw Data Table ----
st.header("原始数据")
st.dataframe(df, use_container_width=True, height=300)

# ---- Section 3: Target Distribution ----
st.header("目标变量分布 (subscribe)")
fig, axes = plt.subplots(1, 2, figsize=(10, 4))
counts = df["subscribe"].value_counts()
axes[0].pie(counts.values, labels=counts.index, autopct="%1.1f%%", colors=["#ff6b6b", "#51cf66"])
axes[0].set_title("认购比例 (饼图)")
axes[1].bar(counts.index, counts.values, color=["#ff6b6b", "#51cf66"])
axes[1].set_title("认购数量 (柱状图)")
for i, v in enumerate(counts.values):
    axes[1].text(i, v + 50, str(v), ha="center")
st.pyplot(fig)
plt.close()

# ---- Section 4: Feature Distribution ----
st.header("特征分布")
feature_type = st.radio("特征类型", ["数值型", "类别型"], horizontal=True)
if feature_type == "数值型":
    selected = st.selectbox("选择数值特征", NUMERIC_COLS)
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.hist(df[selected].dropna(), bins=50, edgecolor="white", color="#4dabf7")
    ax.set_title(f"{selected} 分布")
    ax.set_xlabel(selected)
    ax.set_ylabel("频数")
    st.pyplot(fig)
    plt.close()
else:
    selected = st.selectbox("选择类别特征", CATEGORICAL_COLS)
    counts = df[selected].value_counts()
    fig, ax = plt.subplots(figsize=(10, 4))
    ax.bar(counts.index.astype(str), counts.values, color="#ffa94d")
    ax.set_title(f"{selected} 分布")
    ax.set_xlabel(selected)
    ax.set_ylabel("频数")
    ax.tick_params(axis="x", rotation=45)
    st.pyplot(fig)
    plt.close()

# ---- Section 5: Correlation Heatmap ----
st.header("数值特征相关性热力图")
corr = df[NUMERIC_COLS].corr()
fig, ax = plt.subplots(figsize=(12, 8))
sns.heatmap(
    corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, square=True, linewidths=0.5, ax=ax
)
ax.set_title("特征间 Pearson 相关系数")
st.pyplot(fig)
plt.close()
