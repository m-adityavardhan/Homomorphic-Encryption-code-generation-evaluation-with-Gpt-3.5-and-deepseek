# Import necessary libraries
import tenseal as ts
import torch

# Initialize the context and keys
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2**40
context.generate_galois_keys()

# Create the input tensor
input_data = torch.randn(1, 1, 10, 10)

# Create the weight tensor
weight_data = torch.randn(1, 1, 3, 3)

# Encrypt the input and weight tensors
encrypted_input = ts.ckks_vector(context, input_data)
encrypted_weight = ts.ckks_vector(context, weight_data)

# Add padding and strides
padding = (1, 1)
strides = (1, 1)

# Perform the convolution operation with bias, padding, and strides
encrypted_output = encrypted_input.conv2d_im2col(encrypted_weight, input_data.shape[-2:], weight_data.shape[-2:], padding, strides)

# Add a bias term
bias_data = torch.randn(1)
encrypted_bias = ts.ckks_vector(context, bias_data)

# Add bias to the output
encrypted_output += encrypted_bias

# Decrypt the output tensor
output_data = torch.tensor(encrypted_output.decrypt())

# Print the output tensor
print(output_data)
