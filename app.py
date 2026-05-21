import streamlit as st
import pandas as pd
import plotly.express as px

# Page Config
st.set_page_config(
    page_title="Customer Churn Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Customer Churn Analytics Dashboard")

st.write(
    "Analyze customer churn trends and business insights 😄"
)

# Load Dataset
df = pd.read_csv(
    "WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

# Clean Data
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

df.dropna(inplace=True)

# KPIs
total_customers = len(df)

churn_customers = len(
    df[df["Churn"] == "Yes"]
)

active_customers = len(
    df[df["Churn"] == "No"]
)

churn_rate = round(
    (churn_customers / total_customers) * 100,
    2
)

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Customers",
    total_customers
)

col2.metric(
    "Churn Customers",
    churn_customers
)

col3.metric(
    "Active Customers",
    active_customers
)

col4.metric(
    "Churn Rate",
    f"{churn_rate}%"
)

st.divider()

# Churn Distribution
st.subheader("📌 Churn Distribution")

fig1 = px.pie(
    df,
    names="Churn",
    color="Churn",
    hole=0.5
)

st.plotly_chart(
    fig1,
    use_container_width=True
)

# Gender Analysis
st.subheader("👨‍💼 Gender Wise Churn")

gender_churn = df.groupby(
    ["gender", "Churn"]
).size().reset_index(name="Count")

fig2 = px.bar(
    gender_churn,
    x="gender",
    y="Count",
    color="Churn",
    barmode="group"
)

st.plotly_chart(
    fig2,
    use_container_width=True
)

# Contract Analysis
st.subheader("📄 Contract Type Analysis")

contract_churn = df.groupby(
    ["Contract", "Churn"]
).size().reset_index(name="Count")

fig3 = px.bar(
    contract_churn,
    x="Contract",
    y="Count",
    color="Churn",
    barmode="group"
)

st.plotly_chart(
    fig3,
    use_container_width=True
)

# Payment Method Analysis
st.subheader("💳 Payment Method Analysis")

fig4 = px.histogram(
    df,
    x="PaymentMethod",
    color="Churn"
)

st.plotly_chart(
    fig4,
    use_container_width=True
)

# Monthly Charges Analysis
st.subheader("💰 Monthly Charges vs Churn")

fig5 = px.box(
    df,
    x="Churn",
    y="MonthlyCharges",
    color="Churn"
)

st.plotly_chart(
    fig5,
    use_container_width=True
)

# Customer Table
st.subheader("📋 Customer Data")

st.dataframe(df.head(20))

# Insights
st.subheader("💡 Business Insights")

st.success(
    "Customers with month-to-month contracts have higher churn."
)

st.warning(
    "Electronic check users show increased churn rate."
)

st.info(
    "Long-term contract customers are more stable."
)