import pandas as pd
from sklearn.naive_bayes import GaussianNB
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("diabetes.csv")

# Use only the first 10 rows
df = df.head(10)

# Separate features and target
X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# Split manually: first 6 rows for training, last 4 for testing
X_train = X[:6]
y_train = y[:6]
X_test = X[6:]
y_test = y[6:]

# Create and train the model
model = GaussianNB()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Calculate accuracy
accuracy = accuracy_score(y_test, y_pred) * 100  # convert to percentage

# Print the result
print(f"Accuracy of the classifier is: {accuracy:.0f}%")
