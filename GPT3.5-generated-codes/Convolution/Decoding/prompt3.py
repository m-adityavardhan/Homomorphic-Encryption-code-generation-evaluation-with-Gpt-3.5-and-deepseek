# Import necessary libraries
import numpy as np
import torch
from tenseal import ckks_context, ts

# Create a CKKS context with scale = 2^40 and polynomial modulus degree = 8192
context = ckks_context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[40, 40, 40, 40, 40])

# Generate encryption keys
public_key, secret_key = context.keygen()

# Define input, weight, and bias
input_data = np.random.rand(4, 4)
weight_data = np.random.rand(3, 3)
bias_data = np.random.rand(1)

# Encrypt input, weight, and bias
encrypted_input = ts.ckks_vector(context, input_data.flatten())
encrypted_weight = ts.ckks_vector(context, weight_data.flatten())
encrypted_bias = ts.ckks_vector(context, bias_data)

# Perform 2D convolution
encrypted_output = ts.conv2d(encrypted_input, encrypted_weight, encrypted_bias, 4, 3)

# Decrypt the output
output = encrypted_output.decrypt(secret_key)

# Verify the decrypted output matches torch
torch_input = torch.tensor(input_data, dtype=torch.float32)
torch_weight = torch.tensor(weight_data, dtype=torch.float32)
torch_bias = torch.tensor(bias_data, dtype=torch.float32)
torch_output = torch.nn.functional.conv2d(torch.tensor(input_data, dtype=torch.float32).unsqueeze(0).unsqueeze(0), torch_weight.unsqueeze(0).unsqueeze(0), torch_bias).squeeze().numpy()

# Check if the decrypted output matches torch output
assert np.allclose(output, torch_output, atol=1e-2)

# Print the decrypted output
print("Decrypted Output:")
print(output)
