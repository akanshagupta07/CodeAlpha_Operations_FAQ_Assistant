
import streamlit as st
from problem_analyzer import analyze_problem


st.title("🧠 Operations Problem Analyzer")


st.write(
    "Describe your business problem and AI will analyze the possible root cause and recommendations."
)


problem = st.text_area(
    "Enter your business problem:"
)


if st.button("Analyze Problem"):

    if problem:

        result = analyze_problem(problem)


        st.subheader("Analysis Result")


        for key, value in result.items():

            st.write(
                f"**{key}:** {value}"
            )


    else:

        st.warning(
            "Please enter a problem."
        )