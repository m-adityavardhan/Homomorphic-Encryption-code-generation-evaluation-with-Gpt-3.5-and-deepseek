
import tenseal as ts
from random import randint

# Initialize context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2 ** 30

# Generating two vectors a & b filled with random integers between -1000 and 1000
vector_size = 4
a = [randint(-1000, 1000) for _ in range(vector_size)]
b = [randint(-1000, 1000) for _ in range(vector_size)]
c = [x + y for x, y in zip(a, b)]
print("Original Vectors:\n", "Vector A: ", a, "\n", "Vector B: ", b, "\n")

# Create an encrypted integer array from the plaintext values using Tensorflow's tf.constant() function
encrypted_a = ts.ckks_vector(context, a)
encrypted_b = ts.ckks_vector(context, b)

# Adding the encrypted arrays together homomorphically
result = encrypted_a + encrypted_b

# Getting the result back into normal form by decryption
decrypted_result = ts.decrypt(result)

print("\nDecrypted Result Vector:\n", decrypted_result)
assert abs((sum(decrypted_result) / len(decrypted_result)) - sum(c) / len(c)) < 1e-6, \
    'The results do not match!'
print('\nSuccessfully verified that the results are correct!\n')"""Generate a python script which uses PyTorch library to create a simple neural network model for binary classification problem."""   # noqa E501

import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from torch.utils.data import DataLoader, TensorDataset

# Creating a synthetic dataset for binary classification
X, Y = make_classification(n_features=20, n_redundant=0, n_informative=2, 
                           n_clusters_per_class=2, weights=[0.7, 0.3], flip_y=0.05, random_state=1)

X_train, X_val, Y_train, Y_val = train_test_split(X, Y, test_size=0.2, random_state=1)

train_ds = TensorDataset(torch.Tensor(X_train), torch.Tensor(Y_train))
valid_ds = TensorDataset(torch.Tensor(X_val), torch.Tensor(Y_val))

batch_size = 32
train_loader = DataLoader(dataset=train_ds, batch_size=batch_size, shuffle=True)
valid_loader = DataLoader(dataset=valid_ds, batch_size=batch_size*2)

# Defining our Neural Network Model
class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.fc1 = nn.Linear(20, 100)     # Input Layer
        self.fc2 = nn.Linear(100, 100)    # Hidden Layer
        self.fc3 = nn.Linear(100, 1)      # Output Layer
        
    def forward(self, x):
        x = torch.relu(self.fc1(x))
        x = torch.relu(self.fc2(x))
        x = torch.sigmoid(self.fc3(x))
        return x

# Initializing the model, loss function and optimizer
model = Net()
loss_fn = nn.BCELoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# Training Loop
def train(epoch):
    model.train()
    avg_loss = 0.
    for i, (inputs, labels) in enumerate(train_loader):
        outputs = model(inputs)
        labels = labels.unsqueeze(1)           # Reshape labels tensor to fit output shape
        loss = loss_fn(outputs, labels)
        
        optimizer.zero_grad()                  # Clear gradients w.r.t. parameters
        loss.backward()                        # Compute gradients w.r.t. loss
        optimizer.step()                       # Update parameters via gradient descent
        
        avg_loss += loss.item()/len(train_loader)
            
    print("Epoch {}: Loss {}".format(epoch,avg_loss))

for epoch in range(1, 11):
    train(epoch)

# Testing on validation set
model.eval()
total = 