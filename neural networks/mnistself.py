import cupy as cp
import numpy as np
from tensorflow.keras.datasets import mnist

(train_images, train_labels), (test_images, test_labels) = mnist.load_data()

w1 = cp.random.randn(256, 784) * cp.sqrt(2. / 784)
w2 = cp.random.randn(128, 256) * cp.sqrt(2. / 256)
w3 = cp.random.randn(64, 128) * cp.sqrt(2. / 128)
w4 = cp.random.randn(16, 64) * cp.sqrt(2. / 64)
w5 = cp.random.randn(10, 16) * cp.sqrt(2. / 16)
b1 = cp.zeros((256, 1))
b2 = cp.zeros((128, 1))
b3 = cp.zeros((64, 1))
b4 = cp.zeros((16, 1))
b5 = cp.zeros((10, 1))
epoch = 20

for e in range(epoch):
    for i in range(len(train_images)):
        x = train_images[i].reshape(784, 1)/255
        target_number = train_labels[i]
        y = cp.zeros((10, 1))
        y[target_number] = 1.0
        lr = 0.01
        z1 = cp.dot(w1, x) + b1
        a1 = cp.maximum(0, z1)
        z2 = cp.dot(w2, a1) + b2
        a2 = cp.maximum(0, z2)
        z3 = cp.dot(w3, a2) + b3
        a3 = cp.maximum(0, z3)
        z4 = cp.dot(w4, a3) + b4
        a4 = cp.maximum(0, z4)
        z5 = cp.dot(w5, a4) + b5
        a5 = 1/(1+cp.exp(-z5))

        da5 = 2*(a5 - y)
        dz5 = da5 * (a5 * (1-a5))
        dw5 = cp.dot(dz5, a4.T)
        db5 = cp.sum(dz5, axis=1, keepdims=True)

        dz4 = cp.dot(w5.T, dz5) * (z4 > 0)
        dw4 = cp.dot(dz4, a3.T)
        db4 = cp.sum(dz4, axis=1, keepdims=True)

        dz3 = cp.dot(w4.T, dz4) * (z3 > 0)
        dw3 = cp.dot(dz3, a2.T)
        db3 = cp.sum(dz3, axis=1, keepdims=True)

        dz2 = cp.dot(w3.T, dz3) * (z2 > 0)
        dw2 = cp.dot(dz2, a1.T)
        db2 = cp.sum(dz2, axis=1, keepdims=True)

        dz1 = cp.dot(w2.T, dz2) * (z1 > 0)
        dw1 = cp.dot(dz1, x.T)
        db1 = cp.sum(dz1, axis=1, keepdims=True)

        w1 = w1 - (lr * dw1)
        w2 = w2 - (lr * dw2)
        w3 = w3 - (lr * dw3)
        w4 = w4 - (lr * dw4)
        w5 = w5 - (lr * dw5)
        b1 = b1 - (lr * db1)
        b2 = b2 - (lr * db2)
        b3 = b3 - (lr * db3)
        b4 = b4 - (lr * db4)
        b5 = b5 - (lr * db5)
        if i % 1000 == 0:
            cost = cp.sum((a5-y)**2)
            print(f"Epoch {e} : iteration {i} : cost{cost}")


np.savez("my_trained_modelself.npz", w1=w1, w2=w2, w3=w3,
         w4=w4, w5=w5, b1=b1, b2=b2, b3=b3, b4=b4, b5=b5)
print("Data saved in file my_trained_modelself.npz")
