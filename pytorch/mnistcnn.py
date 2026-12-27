import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

if __name__ == "__main__":
    device = torch.device("cuda" if torch.cuda.is_available()
                          else "cpu")
    print(f"using device :{device}")
    transform = transforms.Compose([transforms.ToTensor()])

    epoch = 20

    train_datasets = datasets.MNIST(
        root="/.data",
        train=True,
        download=True,
        transform=transform
    )

    test_datasets = datasets.MNIST(
        root="/.data",
        train=False,
        download=True,
        transform=transform
    )

    print(f"Train samples: {len(train_datasets)}")
    print(f"Test samples: {len(test_datasets)}")
    print(f"Image shape: {train_datasets[0][0].shape}")
    print(f"label example: {train_datasets[0][1]}")

    class mesh(nn.Module):
        def __init__(self):
            super().__init__()
            self.conv1 = nn.Conv2d(1, 32, kernel_size=3, padding=1)
            self.conv2 = nn.Conv2d(32, 64, kernel_size=3, padding=1)
            self.conv3 = nn.Conv2d(64, 32, kernel_size=3, padding=1)
            self.pool = nn.MaxPool2d(kernel_size=2, stride=2)
            self.output = nn.Linear(32*7*7, 10)
            self.dropout = nn.Dropout(0.3)

        def forward(self, x):
            x = torch.relu(self.conv1(x))
            x = self.pool(x)
            x = torch.relu(self.conv2(x))
            x = self.pool(x)
            x = torch.relu(self.conv3(x))
            x = x.view(x.size(0), -1)
            x = self.dropout(x)
            x = self.output(x)
            return x

    mnistdataset = train_datasets
    mnisttestset = test_datasets
    model = mesh().to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.Adam(model.parameters(), lr=0.001)
    mnistloader = DataLoader(
        mnistdataset,
        batch_size=512,
        shuffle=True,
        num_workers=4,
        pin_memory=True,
        persistent_workers=True
    )

    mnisttestloader = DataLoader(
        mnisttestset,
        batch_size=512,
        shuffle=False,
        num_workers=4,
        pin_memory=True,
        persistent_workers=True
    )

    for e in range(epoch):
        model.train()
        for batch_data, batch_label in mnistloader:
            batch_data = batch_data.to(device)
            batch_label = batch_label.to(device)
            optimizer.zero_grad()
            prediction = model(batch_data)
            loss = criterion(prediction, batch_label)
            loss.backward()
            optimizer.step()

        model.eval()
        correct = 0
        total = 0

        for test_data, test_label in mnisttestloader:
            with torch.no_grad():
                test_data = test_data.to(device)
                test_label = test_label.to(device)
                outputs = model(test_data)
                _, predicted = torch.max(outputs, dim=1)
                correct += (predicted == test_label).sum().item()
                total += test_label.size(0)

        accuracy = correct/total * 100
        print(f"Epoch:{e+1}, Accuracy: {accuracy} with loss :{loss.item()}")

    torch.save(model.state_dict(), "mnist_cnn.pth")
