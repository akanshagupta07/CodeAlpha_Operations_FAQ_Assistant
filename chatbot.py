
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import preprocess_text


class OpsAssistChatbot:

    def __init__(self, csv_path):

        self.df = pd.read_csv(csv_path)

        # Preprocess all questions
        self.df["processed_question"] = self.df["question"].apply(
            preprocess_text
        )

        # Convert questions into vectors
        self.vectorizer = TfidfVectorizer()

        self.question_vectors = self.vectorizer.fit_transform(
            self.df["processed_question"]
        )


    def get_answer(self, user_question):

        processed_question = preprocess_text(user_question)

        user_vector = self.vectorizer.transform(
            [processed_question]
        )

        similarity = cosine_similarity(
            user_vector,
            self.question_vectors
        )

        best_match = similarity.argmax()

        confidence = float(similarity[0][best_match])


        # -------------------------------
        # FALLBACK FOR UNKNOWN QUESTIONS
        # -------------------------------

        if confidence < 0.35:

            return {

                "issue_type":
                    "General Operations Issue",

                "priority":
                    "Medium",

                "business_impact":
                    "The issue may affect operational efficiency, productivity, cost, quality, and business performance.",

                "root_cause":
                    "Possible causes may include process gaps, resource constraints, communication issues, inefficient workflows, or management challenges.",

                "recommendation":
                    "Collect relevant data, perform root cause analysis, identify improvement opportunities, implement corrective actions, and monitor results.",

                "kpis":
                    "Productivity, Cost Reduction, Quality Score, Employee Satisfaction, Process Efficiency",

                "responsible_team":
                    "Operations Team",

                "category":
                    "Operational Excellence",

                "confidence":
                    confidence
            }


        # -------------------------------
        # RETURN CSV KNOWLEDGE BASE ANSWER
        # -------------------------------

        row = self.df.iloc[best_match]


        return {

            "issue_type":
                row["issue_type"],

            "priority":
                row["priority"],

            "business_impact":
                row["business_impact"],

            "root_cause":
                row["root_cause"],

            "recommendation":
                row["recommendation"],

            "kpis":
                row["kpis"],

            "responsible_team":
                row["responsible_team"],

            "category":
                row["category"],

            "confidence":
                confidence
        }