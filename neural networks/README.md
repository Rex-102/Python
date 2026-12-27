# Neural networks from scratch

Fully connected neural networks for handwritten digits (MNIST) and letters (EMNIST), with the forward pass, backpropagation and gradient descent written by hand. NumPy and CuPy do the array maths; TensorFlow is used only to load the datasets.

## Files

| File | What it does |
| --- | --- |
| `mnistself.py` | Trains the digit classifier |
| `mnisttest.py` | Tests it on the MNIST test set |
| `my_trained_modelself.npz` | Saved digit model weights |
| `alphabetrecog.py` | Trains the letter classifier |
| `alphabetrecogtesting.py` | Tests it on the EMNIST Letters test set |
| `alphabettrainingdata.npz` | Saved letter model weights |

## Models

| | Digits (MNIST) | Letters (EMNIST) |
| --- | --- | --- |
| Layers | 784-256-128-64-16-10 | 784-256-128-64-32-26 |
| Hidden activation | ReLU | Leaky ReLU (0.01) |
| Output activation | Sigmoid | Sigmoid |
| Loss | Squared error | Squared error |
| Batch size | 1 | 64 |
| Learning rate | 0.01 | 0.1 |
| Epochs | 20 | 50 |

Both use He initialization.

## Results

The digit classifier reaches **98.12% accuracy** on MNIST.

## Running it

Training uses CuPy, so it needs an NVIDIA GPU with CUDA. The test scripts run on the CPU.

```bash
pip install numpy tensorflow tensorflow-datasets
pip install cupy-cuda12x   # training only; match your CUDA version
```

Run the scripts from inside this folder:

```bash
python mnisttest.py
python alphabetrecogtesting.py
```

To retrain, run `mnistself.py` or `alphabetrecog.py`. This overwrites the saved weights.
