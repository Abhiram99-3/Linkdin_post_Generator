import re
from sklearn.ensemble import RandomForestClassifier
import numpy as np

# Pre-trained model (dummy) — no saving/loading
# Directly defining and training inside code for simplicity
data = [
    ("AI is the future! #AI #ML 😀🔥", 2),
    ("Today I had coffee ☕ #life", 0),
    ("Exploring LangChain and LLMs for GenAI projects #AI #GenAI #LangChain", 2),
    ("Happy Friday everyone! 😀 #motivation", 1),
    ("Detailed guide on Transformers architecture... #DeepLearning #AI", 2)
]

def extract_features(post):
    length = len(post.split())
    hashtags = len(re.findall(r"#\w+", post))
    emojis = len(re.findall(r"[😀🔥☕]", post))
    return [length, hashtags, emojis]

X = np.array([extract_features(post) for post, _ in data])
y = [label for _, label in data]

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

def predict_engagement(post):
    features = [extract_features(post)]
    prediction = model.predict(features)[0]
    labels = {0: "Low Engagement", 1: "Medium Engagement", 2: "High Engagement"}
    return labels[prediction]

if __name__ == "__main__":
    test_post = "AI is changing the world! #AI #Future 😀🔥"
    print("Predicted Engagement:", predict_engagement(test_post))
