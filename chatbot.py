
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from preprocess import preprocess_text


class OpsAssistChatbot:

    def __init__(self, csv_path):

        self.df = pd.read_csv(csv_path)

        # Preprocess all questions
        self.df["processed_question"] = self.df["question"].apply(preprocess_text)

        # Convert text into vectors
        self.vectorizer = TfidfVectorizer()

        self.question_vectors = self.vectorizer.fit_transform(
            self.df["processed_question"]
        )

    def get_answer(self, user_question):

        processed_question = preprocess_text(user_question)

        user_vector = self.vectorizer.transform([processed_question])

        similarity = cosine_similarity(
            user_vector,
            self.question_vectors
        )

        best_match = similarity.argmax()

        confidence = float(similarity[0][best_match])

        row = self.df.iloc[best_match]

        return {
            "issue_type": row["issue_type"],
            "priority": row["priority"],
            "business_impact": row["business_impact"],
            "root_cause": row["root_cause"],
            "recommendation": row["recommendation"],
            "kpis": row["kpis"],
            "responsible_team": row["responsible_team"],
            "category": row["category"],
            "confidence": confidence
        }