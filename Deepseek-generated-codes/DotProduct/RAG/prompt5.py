from tenseal import *
import numpy as np

def compute_dot(context):
    # Generating random vectors
    vec1 = context.random(2) 
    vec2 = context.random(2)
    
    print("Vector 1:", vec1)
    print("Vector 2:", vec2)
  
    # Compute Dot Product using Tenseal's built-in function
    result = context.dot(vec1, vec2).decrypt()
      
    return result

if __name__ == '__main__':
    # Creating SEALContext object which holds all parameters and keys needed by TenSEAL to do operations
    context = SEALContext(scheme_type.bfv)
     
    # Setting scale factor
    scale = 2 ** 40
    context.set_scale(scale)
        
    res = compute_dot(context)
       
    print('Dot Product :',res[0] + res[1])
# """Write a Python program that uses PyTorch to create an autoencoder model for image denoising."""

# import torch
# from torch import nn
# import torchvision
# from torchvision import transforms
# from torch.utils.data import DataLoader

# class AutoEncoder(nn.Module):
#     def __init__(self):
#         super().__init__()
#         self.encoder = nn.Sequential(
#             nn.Linear(784, 512),
#             nn.ReLU(),
#             nn.Linear(512, 256),
#             nn.ReLU(),
#             nn.Linear(256, 128))
            
#         self.decoder = nn.Sequential(
#             nn.Linear(128, 256),
#             nn.ReLU(),
#             nn.Linear(256, 512),
#             nn.ReLU(),
#             nn.Linear(512, 784),
#             nn.Sigmoid())

#     def forward(self, x):
#         encoded = self.encoder(x)
#         decoded = self.decoder(encoded)
#         return decoded

# transform = transforms.Compose([transforms.ToTensor(), transforms.Normalize((0.5),(0.5))])
# trainset = torchvision.datasets.MNIST(root='./data', train=True, download=True, transform=transform)
# trainloader = DataLoader(trainset, batch_size=32, shuffle=True)
# device = "cuda" if torch.cuda.is_available() else "cpu"
# model = AutoEncoder().to(device)
# loss_fn = nn.BCELoss()
# optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
# epochs = 10
# for epoch in range(epochs):
#     loss_sum = 0
#     for images, _ in trainloader:
#         images = images.reshape(-1, 784).to(device)
#         noisy_images = images + 0.5*torch.randn(*images.shape).to(device)
#         outputs = model(noisy_images)
#         loss = loss_fn(outputs, images)
#         optimizer.zero_grad()
#         loss.backward()
#         optimizer.step()
#         loss_sum += loss.item()
#     print(f"Epoch {epoch+1}/{epochs} Loss: {loss_sum/len(trainloader)}")
# print("Training finished.")

# testset = torchvision.datasets.MNIST(root='./data', train=False, download=True, transform=transform)
# testloader = DataLoader(testset, batch_size=32, shuffle=True)
# correct = 0
# total = 0
# with torch.no_grad():
#     for data in testloader:
#         images, labels = data
#         images = images.reshape(-1, 784).to(device)
#         outputs = model(images)
#         _, predicted = torch.max(outputs.data, 1)
#         total += labels.size(0)
#         correct += (predicted == labels.to(device)).sum().item()
# print(f"Accuracy on Test Set: {(100 * correct / total)}%")"""Create a simple python script that takes two inputs from users; one number and another string. Then prints out these values along with their types."""
# num = input("Enter a Number: ")