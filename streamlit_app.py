
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from chatbot import OpsAssistChatbot


# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="OpsAssist AI",
    page_icon="📊",
    layout="wide"
)


# -----------------------------
# Session State
# -----------------------------

if "selected_problem" not in st.session_state:
    st.session_state["selected_problem"] = ""


# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.title("📊 OpsAssist AI")

    st.write(
        """
        ### About Project

        OpsAssist AI is an intelligent operations 
        decision-support assistant.

        It analyzes business problems and provides:

        - Root Cause Analysis
        - Business Impact
        - Recommended Actions
        - KPIs
        - Responsible Teams
        """
    )

    st.divider()

    st.subheader("🤖 AI Approach")

    st.write(
        """
        Technologies Used:

        ✅ NLP Text Processing  
        ✅ TF-IDF Vectorization  
        ✅ Cosine Similarity  
        ✅ Confidence-Based Analysis
        """
    )

    st.divider()

    st.subheader("📌 Use Cases")

    st.write(
        """
        • Employee Issues

        • Customer Complaints

        • Supply Chain Problems

        • Process Inefficiencies

        • Operational Challenges
        """
    )

    st.divider()

    st.caption(
        "Built using Python, Streamlit, NLP & Machine Learning"
    )


# -----------------------------
# Load Chatbot
# -----------------------------

bot = OpsAssistChatbot(
    "data/operations_faq.csv"
)


# -----------------------------
# Main Page
# -----------------------------

st.title("📊 OpsAssist AI")

st.subheader(
    "Intelligent Operations Decision Support Assistant"
)


st.write(
    "Analyze operational challenges using AI-powered decision support."
)


# -----------------------------
# Sample Problems
# -----------------------------

st.subheader(
    "💡 Try Sample Business Problems"
)


sample_problems = [

    "Customer complaints have increased due to delayed deliveries",

    "Employees are leaving the company frequently",

    "Warehouse productivity has decreased",

    "Inventory levels are too high",

    "Supply chain delays are affecting operations"

]


cols = st.columns(3)


for index, problem in enumerate(sample_problems):

    if cols[index % 3].button(problem):

        st.session_state["selected_problem"] = problem



# -----------------------------
# User Input
# -----------------------------

question = st.text_area(

    "💬 Describe your business problem",

    value=st.session_state["selected_problem"],

    height=120,

    placeholder=
    "Example: Customer complaints have increased due to delayed deliveries..."

)



# -----------------------------
# Analyze Button
# -----------------------------

if st.button("🔍 Analyze Problem"):


    if question.strip():


        result = bot.get_answer(question)


        st.success(
            "Analysis Complete"
        )


        # -----------------------------
        # Metrics
        # -----------------------------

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


            confidence_percentage = (
                result["confidence"] * 100
            )


            st.metric(
                "Confidence",
                f"{confidence_percentage:.2f}%"
            )


            # Confidence Explanation

            if confidence_percentage >= 70:

                st.success(
                    "🟢 High Confidence: "
                    "Strong match found in operational knowledge base."
                )


            elif confidence_percentage >= 35:

                st.info(
                    "🟡 Medium Confidence: "
                    "Related problem found, but validation may be required."
                )


            else:

                st.warning(
                    "🔴 Low Confidence: "
                    "No strong match found. General operational analysis provided."
                )



        # -----------------------------
        # Analysis Output
        # -----------------------------


        st.subheader(
            "📉 Business Impact"
        )

        st.info(
            result["business_impact"]
        )



        st.subheader(
            "🔍 Root Cause"
        )

        st.warning(
            result["root_cause"]
        )



        st.subheader(
            "✅ Recommended Actions"
        )

        st.success(
            result["recommendation"]
        )



        st.subheader(
            "📈 Key KPI"
        )

        st.write(
            result["kpis"]
        )



        # -----------------------------
        # KPI Dashboard
        # -----------------------------


        st.divider()

        st.subheader(
            "📊 Operational KPI Dashboard"
        )


        kpi_data = pd.DataFrame(

            {

                "Metric":
                [

                    "Productivity",

                    "Quality",

                    "Customer Satisfaction",

                    "Process Efficiency",

                    "Employee Satisfaction"

                ],


                "Score":
                [

                    78,

                    85,

                    72,

                    80,

                    75

                ]

            }

        )



        dashboard_col1, dashboard_col2 = st.columns(2)



        with dashboard_col1:


            st.write(
                "### KPI Performance"
            )


            st.dataframe(
                kpi_data,
                hide_index=True
            )



        with dashboard_col2:


            st.write(
                "### KPI Visualization"
            )


            fig, ax = plt.subplots()


            ax.bar(

                kpi_data["Metric"],

                kpi_data["Score"]

            )


            ax.set_ylabel(
                "Performance Score (%)"
            )


            ax.set_ylim(
                0,
                100
            )


            plt.xticks(
                rotation=45,
                ha="right"
            )


            st.pyplot(fig)



    else:

        st.warning(
            "Please enter a business problem first."
        )
    import streamlit as st

st.image("assets/dashboard.png")

st.image("assets/result1.png")

st.image("assets/result2.png")

st.image("assets/kpi.png")