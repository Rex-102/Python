import numpy as np
import cupy as cp
import tensorflow_datasets as tfds

ds_train, ds_test = tfds.load(
    'emnist/letters', split=['train', 'test'], batch_size=-1, as_supervised=True)

train_images, train_labels = tfds.as_numpy(ds_train)
test_images, test_labels = tfds.as_numpy(ds_test)

train_images = train_images.squeeze()
test_images = test_images.squeeze()

print(
    f"Loaded {len(train_images)} training images and {len(test_images)} test images!")

w1 = cp.random.randn(256, 784) * cp.sqrt(2.0 / 784)
b1 = cp.zeros((256, 1))
w2 = cp.random.randn(128, 256) * cp.sqrt(2.0 / 256)
b2 = cp.zeros((128, 1))
w3 = cp.random.randn(64, 128) * cp.sqrt(2.0 / 128)
b3 = cp.zeros((64, 1))
w4 = cp.random.randn(32, 64) * cp.sqrt(2.0 / 64)
b4 = cp.zeros((32, 1))
w5 = cp.random.randn(26, 32) * cp.sqrt(2.0 / 32)
b5 = cp.zeros((26, 1))

epoch = 50
lr = 0.1
batch_size = 64

train_labels = train_labels - 1
test_labels = test_labels - 1

for e in range(epoch):
    indices = np.random.permutation(len(train_images))
    train_images = train_images[indices]
    train_labels = train_labels[indices]

    for i in range(0, len(train_images), batch_size):
        x_batch = train_images[i:i+batch_size].reshape(-1, 784)
        y_labels = train_labels[i:i+batch_size]
        bs = len(x_batch)

        x = cp.array(x_batch.T / 255.0)

        y = cp.zeros((26, bs))
        for j, label in enumerate(y_labels):
            y[label, j] = 1.0

        z1 = cp.dot(w1, x) + b1
        a1 = cp.where(z1 > 0, z1, z1*0.01)
        z2 = cp.dot(w2, a1) + b2
        a2 = cp.where(z2 > 0, z2, z2*0.01)
        z3 = cp.dot(w3, a2) + b3
        a3 = cp.where(z3 > 0, z3, z3*0.01)
        z4 = cp.dot(w4, a3) + b4
        a4 = cp.where(z4 > 0, z4, z4*0.01)
        z5 = cp.dot(w5, a4) + b5
        a5 = 1 / (1 + cp.exp(-z5))

        cost = cp.sum((a5 - y)**2) / bs

        da5 = 2 * (a5 - y) / bs
        dz5 = da5 * a5 * (1 - a5)
        dw5 = cp.dot(dz5, a4.T)
        db5 = cp.sum(dz5, axis=1, keepdims=True)

        dz4 = cp.dot(w5.T, dz5) * cp.where(z4 > 0, 1.0, 0.01)
        dw4 = cp.dot(dz4, a3.T)
        db4 = cp.sum(dz4, axis=1, keepdims=True)

        dz3 = cp.dot(w4.T, dz4) * cp.where(z3 > 0, 1.0, 0.01)
        dw3 = cp.dot(dz3, a2.T)
        db3 = cp.sum(dz3, axis=1, keepdims=True)

        dz2 = cp.dot(w3.T, dz3) * cp.where(z2 > 0, 1.0, 0.01)
        dw2 = cp.dot(dz2, a1.T)
        db2 = cp.sum(dz2, axis=1, keepdims=True)

        dz1 = cp.dot(w2.T, dz2) * cp.where(z1 > 0, 1.0, 0.01)
        dw1 = cp.dot(dz1, x.T)
        db1 = cp.sum(dz1, axis=1, keepdims=True)

        w1 -= lr * dw1
        w2 -= lr * dw2
        w3 -= lr * dw3
        w4 -= lr * dw4
        w5 -= lr * dw5
        b1 -= lr * db1
        b2 -= lr * db2
        b3 -= lr * db3
        b4 -= lr * db4
        b5 -= lr * db5

        if (i // batch_size) % 200 == 0:
            print(
                f"Epoch {e} | batch {i//batch_size} | cost {float(cost):.4f}")

np.savez("alphabettrainingdata.npz",
         w1=cp.asnumpy(w1), w2=cp.asnumpy(w2), w3=cp.asnumpy(w3),
         w4=cp.asnumpy(w4), w5=cp.asnumpy(w5),
         b1=cp.asnumpy(b1), b2=cp.asnumpy(b2), b3=cp.asnumpy(b3),
         b4=cp.asnumpy(b4), b5=cp.asnumpy(b5))
print("Training data saved successfully!")
