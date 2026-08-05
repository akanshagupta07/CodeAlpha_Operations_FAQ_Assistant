
import streamlit as st
from chatbot import OpsAssistChatbot

st.set_page_config(
    page_title="OpsAssist AI",
    page_icon="📊",
    layout="wide"
)

bot = OpsAssistChatbot("data/operations_faq.csv")

st.title("📊 OpsAssist AI")
st.subheader("Intelligent Operations Decision Support Assistant")

st.write(
    "Analyze operational challenges using AI-powered decision support."
)

question = st.text_area(
    "Describe your business problem",
    height=120
)

if st.button("Analyze"):

    if question.strip():

        result = bot.get_answer(question)

        st.success("Analysis Complete")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Issue Type", result["issue_type"])
            st.metric("Priority", result["priority"])
            st.metric("Category", result["category"])

        with col2:
            st.metric("Responsible Team", result["responsible_team"])
            st.metric(
                "Confidence",
                f"{result['confidence']*100:.2f}%"
            )

        st.subheader("Business Impact")
        st.info(result["business_impact"])

        st.subheader("Root Cause")
        st.warning(result["root_cause"])

        st.subheader("Recommended Actions")
        st.success(result["recommendation"])

        st.subheader("Key KPI")
        st.write(result["kpis"])