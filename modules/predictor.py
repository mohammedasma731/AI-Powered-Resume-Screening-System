import joblib

# Load model and vectorizer
model = joblib.load("model/model.pkl")
tfidf = joblib.load("model/tfidf.pkl")


def predict_job_role(resume_text):
    """
    Predict the single best job role.
    """
    vector = tfidf.transform([resume_text])
    prediction = model.predict(vector)
    return prediction[0]


def predict_top_roles(resume_text, top_n=3):
    """
    Return top N predicted roles with confidence.
    """

    vector = tfidf.transform([resume_text])

    # Works with Logistic Regression
    if hasattr(model, "predict_proba"):

        probabilities = model.predict_proba(vector)[0]

        classes = model.classes_

        results = list(zip(classes, probabilities))

        results = sorted(
            results,
            key=lambda x: x[1],
            reverse=True
        )

        return results[:top_n]

    # Fallback for models without predict_proba
    prediction = model.predict(vector)[0]

    return [(prediction, 1.0)]