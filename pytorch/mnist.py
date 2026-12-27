import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

epoch_nums = 100

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Using device :{device}")
transform = transforms.Compose([transforms.ToTensor()])

train_datasets = datasets.MNIST(
    root="./data",
    train=True,
    download=True,
    transform=transform
)

test_datasets = datasets.MNIST(
    root="./data",
    train=False,
    download=True,
    transform=transform
)

print(f"Train samples: {len(train_datasets)}")
print(f"Test samples: {len(test_datasets)}")
print(f"Image shape: {train_datasets[0][0].shape}")
print(f"Label example: {train_datasets[0][1]}")


class mesh(nn.Module):
    def __init__(self):
        super().__init__()
        self.layer1 = nn.Linear(784, 256)
        self.layer2 = nn.Linear(256, 128)
        self.layer3 = nn.Linear(128, 64)
        self.layer4 = nn.Linear(64, 32)
        self.layer5 = nn.Linear(32, 10)

    def forward(self, x):
        x = x.view(x.size(0), -1)
        x = torch.relu(self.layer1(x))
        x = torch.relu(self.layer2(x))
        x = torch.relu(self.layer3(x))
        x = torch.relu(self.layer4(x))
        x = self.layer5(x)
        return x


mnistdataset = train_datasets
mnisttestset = test_datasets

model = mesh().to(device)
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)
mnistloader = DataLoader(
    mnistdataset,
    batch_size=32,
    shuffle=True
)

mnisttestloader = DataLoader(
    mnisttestset,
    batch_size=32,
    shuffle=False
)

for epochs in range(epoch_nums):
    for batch_data, batch_labels in mnistloader:
        batch_data = batch_data.to(device)
        batch_labels = batch_labels.to(device)
        optimizer.zero_grad()
        prediction = model(batch_data)
        loss = criterion(prediction, batch_labels)
        loss.backward()
        optimizer.step()

    model.eval()
    correct = 0
    total = 0
    for test_data, test_labels in mnisttestloader:
        with torch.no_grad():
            test_data = test_data.to(device)
            test_labels = test_labels.to(device)
            outputs = model(test_data)
            _, predicted = torch.max(outputs, dim=1)
            correct += (predicted == test_labels).sum().item()
            total += test_labels.size(0)

    accuracy = correct/total * 100
    print(f"Epoch: {epochs+1}, Accuracy: {accuracy} with loss: {loss.item()}")

torch.save(model.state_dict(), "mnist_model.pth")
