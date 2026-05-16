# 📌 Step 1: Import libraries
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report

# 📌 Step 2: Sample dataset (tu CSV bhi use kar sakta hai)
data = {
    'message': [
        'Win money now!!!',
        'Hi, how are you?',
        'Claim your free prize',
        'Let’s meet tomorrow',
        'Congratulations! You won lottery',
        'Call me when free'
    ],
    'label': [1, 0, 1, 0, 1, 0]  # 1 = spam, 0 = not spam
}

df = pd.DataFrame(data)

# 📌 Step 3: Split data
X_train, X_test, y_train, y_test = train_test_split(
    df['message'], df['label'], test_size=0.3, random_state=42
)

# 📌 Step 4: Convert text to numbers
vectorizer = CountVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# 📌 Step 5: Train model
model = MultinomialNB()
model.fit(X_train_vec, y_train)

# 📌 Step 6: Prediction
y_pred = model.predict(X_test_vec)

# 📌 Step 7: Evaluation
print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nReport:\n", classification_report(y_test, y_pred))

# 📌 Step 8: Test with custom input
sample = ["Free offer just for you"]
sample_vec = vectorizer.transform(sample)
prediction = model.predict(sample_vec)

print("\nCustom Test:")
print(sample[0], "->", "Spam" if prediction[0] == 1 else "Not Spam")