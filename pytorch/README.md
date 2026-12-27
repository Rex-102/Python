# PyTorch: MNIST classifiers

Two handwritten digit classifiers built in PyTorch: a fully connected network and a convolutional network.

## Files

| File | Model |
| --- | --- |
| `mnist.py` | Fully connected network (784-256-128-64-32-10, ReLU) |
| `mnistcnn.py` | CNN (three 3×3 conv layers with 32, 64 and 32 channels, two max pools, dropout 0.3, one linear layer) |

## Training setup

| | `mnist.py` | `mnistcnn.py` |
| --- | --- | --- |
| Loss | Cross-entropy | Cross-entropy |
| Optimizer | Adam (lr 0.001) | Adam (lr 0.001) |
| Batch size | 32 | 512 |
| Epochs | 100 | 20 |
| Saved weights | `mnist_model.pth` | `mnist_cnn.pth` |

Both scripts print test accuracy after every epoch and use a GPU if one is available.

## Running it

```bash
pip install torch torchvision
python mnist.py
python mnistcnn.py
```

MNIST downloads automatically on the first run.
