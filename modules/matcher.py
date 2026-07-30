from sklearn.metrics.pairwise import cosine_similarity
import joblib

# Load TF-IDF Vectorizer
tfidf = joblib.load("model/tfidf.pkl")


def calculate_match(resume_text, job_description):
    """
    Calculate ATS Match Score using Cosine Similarity
    """

    resume_vector = tfidf.transform([resume_text])
    jd_vector = tfidf.transform([job_description])

    similarity = cosine_similarity(
        resume_vector,
        jd_vector
    )[0][0]

    score = round(similarity * 100, 2)

    return score