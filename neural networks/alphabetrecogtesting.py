import numpy as np
import tensorflow_datasets as tfds

brain = np.load("alphabettrainingdata.npz")
w1, b1 = brain['w1'], brain['b1']
w2, b2 = brain['w2'], brain['b2']
w3, b3 = brain['w3'], brain['b3']
w4, b4 = brain['w4'], brain['b4']
w5, b5 = brain['w5'], brain['b5']

print("Loading EMNIST Test Dataset...")
_, ds_test = tfds.load(
    'emnist/letters', split=['train', 'test'], batch_size=-1, as_supervised=True
)

test_images, test_labels = tfds.as_numpy(ds_test)
test_images = test_images.squeeze()

test_labels = test_labels - 1

correct_guesses = 0
total_images = len(test_images)

print(f"Starting the Exam on {total_images} handwritten letters...")

for i in range(len(test_images)):
    x = test_images[i].reshape(784, 1) / 255.0
    actual_label = test_labels[i]

    z1 = np.dot(w1, x) + b1
    a1 = np.where(z1 > 0, z1, z1*0.01)
    z2 = np.dot(w2, a1) + b2
    a2 = np.where(z2 > 0, z2, z2*0.01)
    z3 = np.dot(w3, a2) + b3
    a3 = np.where(z3 > 0, z3, z3*0.01)
    z4 = np.dot(w4, a3) + b4
    a4 = np.where(z4 > 0, z4, z4*0.01)
    z5 = np.dot(w5, a4) + b5
    a5 = 1 / (1 + np.exp(-z5))

    network_guess = np.argmax(a5)

    if network_guess == actual_label:
        correct_guesses += 1
accuracy = (correct_guesses / total_images) * 100
print(f"Alphabet Exam Finished!")
print(f"Final Accuracy: {accuracy:.2f}%")
