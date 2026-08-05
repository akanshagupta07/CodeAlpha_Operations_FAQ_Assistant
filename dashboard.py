
import streamlit as st
import pandas as pd
import plotly.express as px


st.title("📊 OpsAssist AI - Operations Analytics Dashboard")


# Load data

df = pd.read_csv(
    "data/operations_faq.csv"
)


# Dashboard Metrics

st.subheader("Business Overview")


col1, col2, col3, col4 = st.columns(4)


with col1:
    st.metric(
        "Total Issues",
        len(df)
    )


with col2:
    st.metric(
        "High Priority Issues",
        len(df[df["priority"].isin(["High","Critical"])])
    )


with col3:
    st.metric(
        "Categories",
        df["category"].nunique()
    )


with col4:
    st.metric(
        "Teams",
        df["responsible_team"].nunique()
    )



st.divider()



# Priority Chart

st.subheader("Issue Priority Analysis")


priority = df["priority"].value_counts().reset_index()

priority.columns = [
    "Priority",
    "Count"
]


fig = px.bar(
    priority,
    x="Priority",
    y="Count",
    title="Issues by Priority"
)


st.plotly_chart(fig)



# Category Analysis


st.subheader("Problems by Category")


category = (
    df["category"]
    .value_counts()
    .reset_index()
)


category.columns = [
    "Category",
    "Count"
]


fig2 = px.pie(
    category,
    names="Category",
    values="Count",
    title="Category Distribution"
)


st.plotly_chart(fig2)



# Team Analysis


st.subheader("Responsible Team Analysis")


team = (
    df["responsible_team"]
    .value_counts()
    .reset_index()
)


team.columns = [
    "Team",
    "Issues"
]


fig3 = px.bar(
    team,
    x="Team",
    y="Issues",
    title="Issues Handled by Team"
)


st.plotly_chart(fig3)



# Difficulty


st.subheader("Problem Difficulty")


difficulty = df["difficulty"].value_counts()


fig4 = px.bar(
    difficulty,
    title="Difficulty Level"
)


st.plotly_chart(fig4)



# Search Section

st.subheader("🔎 Search Operations Problems")


selected_category = st.selectbox(
    "Choose Category",
    df["category"].unique()
)


filtered = df[
    df["category"] == selected_category
]


st.dataframe(
    filtered[
        [
        "question",
        "priority",
        "recommendation",
        "kpis"
        ]
    ]
)