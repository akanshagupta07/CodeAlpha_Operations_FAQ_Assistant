
import streamlit as st
from chatbot import OpsAssistChatbot
import pandas as pd
import plotly.express as px
from problem_analyzer import analyze_problem


st.set_page_config(
    page_title="OpsAssist AI",
    page_icon="📊",
    layout="wide"
)


# Sidebar Navigation

st.sidebar.title("🚀 OpsAssist AI")

page = st.sidebar.radio(
    "Choose Module",
    [
        "🤖 Chatbot",
        "📊 Dashboard",
        "🧠 Problem Analyzer"
    ]
)


# Load data

df = pd.read_csv(
    "data/operations_faq.csv"
)


# ---------------- CHATBOT ----------------

if page == "🤖 Chatbot":

    bot = OpsAssistChatbot(
        "data/operations_faq.csv"
    )


    st.title("🤖 OpsAssist AI Chatbot")

    st.subheader(
        "Intelligent Operations Decision Support Assistant"
    )


    question = st.text_area(
        "Describe your business problem",
        height=120
    )


    if st.button("Analyze"):

        if question.strip():

            result = bot.get_answer(question)


            st.success(
                "Analysis Complete"
            )


            col1, col2 = st.columns(2)


            with col1:

                st.metric(
                    "Issue Type",
                    result["issue_type"]
                )

                st.metric(
                    "Priority",
                    result["priority"]
                )

                st.metric(
                    "Category",
                    result["category"]
                )


            with col2:

                st.metric(
                    "Responsible Team",
                    result["responsible_team"]
                )

                st.metric(
                    "Confidence",
                    f"{result['confidence']*100:.2f}%"
                )


            st.subheader(
                "Business Impact"
            )

            st.info(
                result["business_impact"]
            )


            st.subheader(
                "Root Cause"
            )

            st.warning(
                result["root_cause"]
            )


            st.subheader(
                "Recommended Actions"
            )

            st.success(
                result["recommendation"]
            )


            st.subheader(
                "Key KPI"
            )

            st.write(
                result["kpis"]
            )



# ---------------- DASHBOARD ----------------


elif page == "📊 Dashboard":


    st.title(
        "📊 Operations Analytics Dashboard"
    )


    st.write(
        "Visual analysis of operational issues."
    )


    col1, col2, col3 = st.columns(3)


    with col1:
        st.metric(
            "Total Problems",
            len(df)
        )


    with col2:
        st.metric(
            "High Priority Issues",
            len(
                df[df["priority"]=="High"]
            )
        )


    with col3:
        st.metric(
            "Categories",
            df["category"].nunique()
        )


    st.subheader(
        "Problems by Category"
    )


    category_count = (
        df["category"]
        .value_counts()
        .reset_index()
    )


    category_count.columns = [
        "Category",
        "Count"
    ]


    fig = px.bar(
        category_count,
        x="Category",
        y="Count"
    )


    st.plotly_chart(fig)



# ---------------- ANALYZER ----------------


elif page == "🧠 Problem Analyzer":


    st.title(
        "🧠 AI Operations Problem Analyzer"
    )


    st.write(
        "Describe your business problem and AI will identify possible causes and recommendations."
    )


    problem = st.text_area(
        "Enter your business problem:"
    )


    if st.button(
        "Analyze Problem"
    ):


        if problem:


            result = analyze_problem(
                problem
            )


            st.subheader(
                "Analysis Result"
            )


            for key, value in result.items():

                st.write(
                    f"**{key}:** {value}"
                )


        else:

            st.warning(
                "Please enter a problem."
            )