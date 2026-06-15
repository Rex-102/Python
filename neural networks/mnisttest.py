import numpy as np
from tensorflow.keras.datasets import mnist

brain = np.load("my_trained_modelself.npz")
w1, b1 = brain['w1'], brain['b1']

(_, _), (test_images, test_labels) = mnist.load_data()

brain = np.load("my_trained_modelself.npz")
w1, b1 = brain['w1'], brain['b1']
w2, b2 = brain['w2'], brain['b2']
w3, b3 = brain['w3'], brain['b3']
w4, b4 = brain['w4'], brain['b4']
w5, b5 = brain['w5'], brain['b5']

correct_guesses = 0
print("Starting")

for i in range(len(test_images)):
    x = test_images[i].reshape(784, 1)/255.0
    test_label = test_labels[i]

    z1 = np.dot(w1, x) + b1
    a1 = np.maximum(0, z1)

    z2 = np.dot(w2, a1) + b2
    a2 = np.maximum(0, z2)

    z3 = np.dot(w3, a2) + b3
    a3 = np.maximum(0, z3)

    z4 = np.dot(w4, a3) + b4
    a4 = np.maximum(0, z4)

    z5 = np.dot(w5, a4) + b5
    a5 = 1/(1+np.exp(-z5))

    network_guess = np.argmax(a5)

    if network_guess == test_label:
        correct_guesses += 1

accuracy = (correct_guesses / len(test_images)) * 100
print(f"Exam Finished! Accuracy: {accuracy:.2f}%")
