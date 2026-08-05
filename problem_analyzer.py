
import pandas as pd
from fuzzywuzzy import process


def analyze_problem(user_problem):

    df = pd.read_csv(
        "data/operations_faq.csv"
    )


    questions = df["question"].tolist()


    match = process.extractOne(
        user_problem,
        questions
    )


    matched_question = match[0]
    confidence = match[1]


    result = df[
        df["question"] == matched_question
    ].iloc[0]


    return {

        "Matched Problem": matched_question,

        "Confidence Score":
        str(confidence) + "%",

        "Issue Type":
        result["issue_type"],

        "Priority":
        result["priority"],

        "Business Impact":
        result["business_impact"],

        "Root Cause":
        result["root_cause"],

        "Recommendation":
        result["recommendation"],

        "KPI":
        result["kpis"],

        "Responsible Team":
        result["responsible_team"],

        "Category":
        result["category"]
    }