

import numpy as np
import pandas as pd

# Create the static dataset
data = {
    'example': [1, 2, 3, 4, 5],
    'sleep': [6, 4, 8, 5, 7],
    'study': [5, 3, 7, 4, 6],
    'percentage': [75, 50, 90, 60, 85]
}

df = pd.DataFrame(data)
print("Original Data:\n", df)

# Use only sleep and study as inputs (X), percentage as output (y)
X = df[['sleep', 'study']].values.astype(float)
y = df[['percentage']].values.astype(float)

# Normalize inputs and output to [0,1]
X_norm = (X - X.min(axis=0)) / (X.max(axis=0) - X.min(axis=0))
y_norm = (y - y.min()) / (y.max() - y.min())

# Neural network parameters
input_size = X_norm.shape[1]  # 2 features: sleep and study
hidden_size = 5
output_size = 1
learning_rate = 0.1
epochs = 2000

# Initialize weights and biases randomly
np.random.seed(42)
W1 = np.random.uniform(size=(input_size, hidden_size))
b1 = np.zeros((1, hidden_size))
W2 = np.random.uniform(size=(hidden_size, output_size))
b2 = np.zeros((1, output_size))

# Activation functions
def sigmoid(x):
    return 1 / (1 + np.exp(-x))

def sigmoid_derivative(x):
    return x * (1 - x)

# Training loop
for epoch in range(epochs):
    # Forward pass
    z1 = np.dot(X_norm, W1) + b1
    a1 = sigmoid(z1)
    z2 = np.dot(a1, W2) + b2
    y_pred = sigmoid(z2)

    # Calculate error
    error = y_norm - y_pred
    loss = np.mean(error**2)

    # Backpropagation
    d_y_pred = error * sigmoid_derivative(y_pred)
    d_W2 = np.dot(a1.T, d_y_pred)
    d_b2 = np.sum(d_y_pred, axis=0, keepdims=True)

    d_a1 = np.dot(d_y_pred, W2.T)
    d_z1 = d_a1 * sigmoid_derivative(a1)
    d_W1 = np.dot(X_norm.T, d_z1)
    d_b1 = np.sum(d_z1, axis=0, keepdims=True)

    # Update weights and biases
    W2 += learning_rate * d_W2
    b2 += learning_rate * d_b2
    W1 += learning_rate * d_W1
    b1 += learning_rate * d_b1

    # Print loss every 200 epochs
    if epoch % 200 == 0:
        print(f"Epoch {epoch}, Loss: {loss:.6f}")

# After training: predict on training data
predictions_norm = y_pred
# Denormalize predictions
predictions = predictions_norm * (y.max() - y.min()) + y.min()

print("\nPredictions on training data:")
for i in range(len(predictions)):
    print(f"Example {df['example'][i]} - Actual: {y[i][0]}, Predicted: {predictions[i][0]:.2f}")
