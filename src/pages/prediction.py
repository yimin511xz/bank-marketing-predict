"""Online prediction page: input form + prediction result."""

import streamlit as st

from src.data_loader import load_data
from src.model_trainer import CATEGORICAL_COLS
from src.predictor import load_pipeline, predict

st.set_page_config(page_title="在线预测", layout="wide")
st.title("客户认购预测")

# Check model availability
pipeline = load_pipeline()
if pipeline is None:
    st.warning("⚠️ 模型尚未训练。请先运行 `python -m src.model_trainer` 训练模型。")
    st.stop()

# Get categorical value options from training data
df = load_data("train")
cat_options = {}
for col in CATEGORICAL_COLS:
    cat_options[col] = sorted(df[col].dropna().unique().tolist())

# Build input form
st.header("客户特征输入")
st.markdown("请填写以下特征,点击**预测**按钮查看该客户是否会认购定期存款。")

with st.form("prediction_form"):
    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.slider("年龄 (age)", 18, 95, 35)
        duration = st.number_input("通话时长秒数 (duration)", 0, 5000, 300)
        campaign = st.number_input("本次活动通话次数 (campaign)", 0, 50, 1)
        pdays = st.number_input("距上次活动天数 (pdays)", 0, 999, 999)
        previous = st.number_input("之前活动通话次数 (previous)", 0, 50, 0)

    with col2:
        job = st.selectbox("职业 (job)", cat_options["job"])
        marital = st.selectbox("婚姻状况 (marital)", cat_options["marital"])
        education = st.selectbox("教育水平 (education)", cat_options["education"])
        default = st.selectbox("是否有违约 (default)", cat_options["default"])
        housing = st.selectbox("是否有房贷 (housing)", cat_options["housing"])

    with col3:
        loan = st.selectbox("是否有个人贷款 (loan)", cat_options["loan"])
        contact = st.selectbox("联系方式 (contact)", cat_options["contact"])
        month = st.selectbox("最后联系月份 (month)", cat_options["month"])
        day_of_week = st.selectbox("最后联系星期 (day_of_week)", cat_options["day_of_week"])
        poutcome = st.selectbox("上次活动结果 (poutcome)", cat_options["poutcome"])

    st.markdown("**经济指标**")
    ec1, ec2, ec3, ec4, ec5 = st.columns(5)
    with ec1:
        emp_var_rate = st.number_input("就业变化率", value=-1.8, step=0.1)
    with ec2:
        cons_price_index = st.number_input("消费价格指数", value=93.0, step=0.1)
    with ec3:
        cons_conf_index = st.number_input("消费者信心指数", value=-40.0, step=0.1)
    with ec4:
        lending_rate3m = st.number_input("3个月贷款利率", value=1.5, step=0.1)
    with ec5:
        nr_employed = st.number_input("就业人数", value=5100.0, step=0.1)

    submitted = st.form_submit_button("🔮 预测", type="primary")

if submitted:
    features = {
        "age": age,
        "duration": duration,
        "campaign": campaign,
        "pdays": pdays,
        "previous": previous,
        "emp_var_rate": emp_var_rate,
        "cons_price_index": cons_price_index,
        "cons_conf_index": cons_conf_index,
        "lending_rate3m": lending_rate3m,
        "nr_employed": nr_employed,
        "job": job,
        "marital": marital,
        "education": education,
        "default": default,
        "housing": housing,
        "loan": loan,
        "contact": contact,
        "month": month,
        "day_of_week": day_of_week,
        "poutcome": poutcome,
    }

    try:
        result = predict(features)
        st.divider()
        st.header("预测结果")
        col_r1, col_r2 = st.columns(2)
        if result["subscribe"]:
            col_r1.success("### ✅ 会认购")
        else:
            col_r1.error("### ❌ 不会认购")
        col_r2.metric("认购概率", f"{result['probability']:.2%}")
    except ValueError as e:
        st.error(f"输入错误: {e}")
