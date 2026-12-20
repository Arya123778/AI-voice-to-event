import joblib
from pathlib import Path
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

MODEL_PATH = Path(__file__).parent / "intent_model.joblib"

# Intents we support. Your dataset in ml/datasets/intents.csv should have
# two columns: text,label  (e.g. "book a meeting with Rahul tomorrow",create_event)
INTENTS = ["create_event", "list_events", "delete_event", "other"]

def train(texts, labels):
    # TF-IDF turns sentences into numeric vectors (word importance),
    # Logistic Regression learns which words point to which intent.
    pipeline = Pipeline([
        ("tfidf", TfidfVectorizer(ngram_range=(1, 2), lowercase=True)),  # 1-2 word phrases
        ("clf", LogisticRegression(max_iter=1000)),
    ])
    pipeline.fit(texts, labels)
    joblib.dump(pipeline, MODEL_PATH)   # save so we don't retrain on every start
    return pipeline

_pipeline = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None

def classify(text: str) -> dict:
    # Safe fallback if the model has not been trained yet: assume the user wants to create an event.
    if _pipeline is None:
        return {"intent": "create_event", "confidence": 0.0}

    probs = _pipeline.predict_proba([text])[0]       # probability for each intent
    best = probs.argmax()
    return {"intent": _pipeline.classes_[best], "confidence": float(probs[best])}
