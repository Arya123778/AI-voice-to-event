import sys
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix

sys.path.append("../backend")                      # so we can import the backend's classifier
from nlp.intent_classifier import train

# Dataset format (ml/datasets/intents.csv):  text,label
df = pd.read_csv("datasets/intents.csv")

# Hold back 20% of the data that the model never sees during training.
X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"], test_size=0.2, stratify=df["label"], random_state=42
)

model = train(X_train.tolist(), y_train.tolist())  # trains AND saves intent_model.joblib

# Evaluate on the unseen 20%: precision / recall / F1 per intent.
preds = model.predict(X_test)
print(classification_report(y_test, preds))
print(confusion_matrix(y_test, preds))             # shows which intents get confused with each other
