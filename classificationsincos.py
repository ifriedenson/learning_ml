import numpy as np
from sklearn.datasets import make_moons

layers = [2, 8, 8, 1]
batch_size = 200

X, y = make_moons(
    n_samples=batch_size,
    noise=0.12,
    random_state=42
)
y = y.reshape(-1, 1)

learning_rate = np.array([8])
weights = []
biases = []

first_save = True

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

for i in range(len(layers)-1):
    weights.append(np.random.randn(layers[i], layers[i+1]))
    biases.append(np.zeros((1, layers[i+1])))

# Forward
for epoch in range(10000):
    weight_grads = []
    bias_grads = []
    activations = [X]

    # Forward propagation
    for i in range(len(layers) - 1):
        activations.append(
            sigmoid(activations[i] @ weights[i] + biases[i])
        )

    # Output delta
    delta = (
        (activations[-1] - y)
        * activations[-1]
        * (1 - activations[-1])
    )

    for i in range(len(layers)-1):
        weight_grads.append(activations[-i - 2].T @ delta / batch_size)
        bias_grads.append(np.sum(delta, axis=0, keepdims=True) / batch_size)

        if i < len(layers)-2:
            delta = (
                    (delta @ weights[-i - 1].T)
                    * activations[-i - 2]
                    * (1 - activations[-i - 2])
            )

        weights[-i-1] -= learning_rate * weight_grads[i]
        biases[-i-1] -= learning_rate * bias_grads[i]

    if (epoch % 100) == 0:

        mode = 'w' if first_save else 'a'

        with open("params.txt", mode) as file:
            file.write(f"Weights: {weights} | Biases: {biases} \n\n")

        first_save = False


test = np.array([
    # BLUE — Class 0 (upper moon)
    [-0.8,  0.6],   # Blue
    [-0.5,  0.9],   # Blue
    [ 0.0,  1.0],   # Blue
    [ 0.5,  0.9],   # Blue
    [ 0.9,  0.5],   # Blue
    [-1.0,  0.1],   # Blue

    # ORANGE — Class 1 (lower moon)
    [ 0.2, -0.3],   # Orange
    [ 0.5, -0.5],   # Orange
    [ 1.0, -0.5],   # Orange
    [ 1.5, -0.4],   # Orange
    [ 2.0,  0.0],   # Orange
    [ 1.8,  0.3],   # Orange
])

test = [test]

for i in range(len(layers) - 1):
    test.append(
        sigmoid(test[i] @ weights[i] + biases[i])
    )
predictions = test[-1]

predicted_classes = (predictions >= 0.5).astype(int)

for i in range(12):
    probability = predictions[i, 0]
    color = "Orange" if predicted_classes[i, 0] == 1 else "Blue"

    print(f"Point {i+1}: {color} | Probability of orange: {probability:.4f}")