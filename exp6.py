import pandas as pd
from sklearn.model_selection import train_test_split             
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, precision_score, recall_score, classification_report

# 🔹 Sample dataset (replace with your own documents)
data = {
    "text": [
        "I love this movie, it's amazing!",
        "What a terrible film. I hated it.",
        "Absolutely wonderful! Great acting and story.",
        "Worst movie ever. Don't waste your time.",
        "I enjoyed the film. It was good.",
        "The movie was bad and boring.",
        "Excellent direction and plot.",
        "Awful! Completely disappointed.",
        "It was a fantastic experience.",
        "Terrible. I walked out of the theater."
    ],
    "label": [1, 0, 1, 0, 1, 0, 1, 0, 1, 0]  # 1 = positive, 0 = negative
}

# 🔹 Create DataFrame
df = pd.DataFrame(data)

# 🔹 Split into train and test sets
X_train, X_test, y_train, y_test = train_test_split(
    df["text"], df["label"], test_size=0.3, random_state=42
)

# 🔹 Convert text to numerical features using TF-IDF
vectorizer = TfidfVectorizer()
X_train_tfidf = vectorizer.fit_transform(X_train)
X_test_tfidf = vectorizer.transform(X_test)

# 🔹 Train Naive Bayes classifier
model = MultinomialNB()
model.fit(X_train_tfidf, y_train)

# 🔹 Predict on test set
y_pred = model.predict(X_test_tfidf) 

# 🔹 Evaluate the model
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)

# 🔹 Display results
print(f"Accuracy:  {accuracy * 100:.2f}%")
print(f"Precision: {precision * 100:.2f}%")
print(f"Recall:    {recall * 100:.2f}%\n")
 
# Detailed classification report
print("Classification Report:")
print(classification_report(y_test, y_pred, target_names=["Negative", "Positive"]))
