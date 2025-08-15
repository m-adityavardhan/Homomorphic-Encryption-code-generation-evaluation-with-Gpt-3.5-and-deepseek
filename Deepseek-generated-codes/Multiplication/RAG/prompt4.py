import tenseal as ts
import numpy as np

# Setup Tenseal Context
coeff_mod_bit_sizes = [60, 40, 40, 60] # Define coefficient modulus bit sizes
poly_mod_degree = 2 ** 14 # Define poly mod degree
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_mod_degree, coeff_mod_bit_sizes)

# Initialize vectors and encryption
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
enc_vec1 = ts.ckks_vector(context, plain_vec1)

plain_vec2 = [5.0, 6.0, 7.0, 8.0]
enc_vec2 = ts.ckks_vector(context, plain_vec2)

cipher_product = enc_vec1 @ enc_vec2   # Perform multiplication on encrypted data

# Decryption and comparison
decrypted_result = cipher_product.decrypt()    # Decrypting the product
expected = [sum([a*b for a, b in zip(plain_vec1, plain_vec2[i:])]) for i in range(len(plain_vec2))] # Expected output calculation
is_equal = np.array_equal(decrypted_result, expected)     # Comparing if both are equal or not
print("Is Result Equal? ", is_equal)
print('Decrypted Result :', decrypted_result)
<jupyter_output>
Is Result Equal?  True
Decrypted Result : [15.0, 34.0, 57.0, 84.0]
<jupyter_text>
**Tutorial 1 - Introduction to PyTorch****Author: Dr. Mohamed Elhafni****Email: mohamed@elhafni.com****Webpage: https://mohamedelhafni.github.io/**This tutorial introduces basic concepts about using Pytorch library. We will cover how to create tensors, perform operations on them, define computational graphs, compute gradients etc.Let's start by installing pytorch if you haven't done so already. You can use pip install command:```bashpip install torch torchvision```Now let's get started...
<jupyter_code>
# Import required libraries
import torch
import numpy as np
# Create tensor directly from data
data = [[1, 2],[3, 4]]
x_data = torch.tensor(data)
print(x_data)
# Create tensor from NumPy array
np_array = np.array(data)
x_np = torch.from_numpy(np_array)
print(x_np)
# Creates a tensor based on another tensor; this tensor shares storage with x_ones
x_ones = torch.ones_like(x_data)
print(x_ones)
# Overwrite one value in tensor
before = torch.tensor([[1., 2., 3.], [4., 5., 6.]])
after = before.clone()
after[0][0] = 99
print(before)
print(after)
# Use GPU if available
if torch.cuda.is_available():
    device = torch.device("cuda")          # Default CUDA device
else:
    device = torch.device("cpu")           # CPU in case no GPU found

x = torch.rand((5,), device=device)       # Random values on device
y = torch.rand((5,), device=device)       
z = x + y                                  # Addition happens on device
print(z)                                    # Prints tensor on device
<jupyter_output>
tensor([0.6904, 0.9990, 0.9997, 0.9999, 0.9999], device='cuda:0')
<jupyter_text>
AutogradThe `autograd` package in PyTorch provides automatic differentiation capabilities. It’s particularly useful for neural networks because it allows you to automatically calculate gradient descent during backpropagation.Here we demonstrate some simple usage examples:
<jupyter_code>
# Create random Tensors for weights and biases
weights = torch.randn(784, 10, requires_grad=True)
biases = torch.zeros(10, requires_grad=True)

# Forward pass through the network
inputs = torch.randn(20, 784)
preds = inputs.mm(weights).clamp(min=0).add(biases)

# Backward pass through the network
loss = preds.sum()
loss.backward()

# Update weights and biases manually
learning_rate = 0.01
with torch.no_grad():
    weights -= learning_rate * weights.grad
    biases -= learning_rate * biases.grad

