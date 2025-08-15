# Import necessary libraries
import numpy as np
import torch
from tenseal import CKKSContext, CKKSEncoder, CKKSDecryptor, CKKSEncoder, CKKSEncryptor, CKKSVector

# Define the CKKS context
context = CKKSContext()
context.generate_galois_keys()
encoder = CKKSEncoder(context)
encryptor = CKKSDecryptor(context, context.secret_key())

# Define the input, weight, and bias tensors from torch
input_tensor = torch.tensor([[1.0, 2.0, 3.0],
                              [4.0, 5.0, 6.0],
                              [7.0, 8.0, 9.0]])

weight_tensor = torch.tensor([[1.0, 0.0, 1.0],
                               [0.0, 1.0, 0.0],
                               [1.0, 0.0, 1.0]])

bias_tensor = torch.tensor([1.0])

# Define the output tensor
output_tensor = torch.nn.functional.conv2d(input_tensor.unsqueeze(0).unsqueeze(0), weight_tensor.unsqueeze(0).unsqueeze(0), bias=bias_tensor)

# Flatten the input and weight tensors
flat_input = input_tensor.flatten().tolist()
flat_weight = weight_tensor.flatten().tolist()

# Encrypt the input and weight vectors
encrypted_input = CKKSVector(context, encoder.encode(flat_input))
encrypted_weight = CKKSVector(context, encoder.encode(flat_weight))

# Perform the convolution operation
encrypted_output = encrypted_input.convolution(encrypted_weight)

# Decrypt the output vector
decrypted_output = encoder.decode(encryptor.decrypt(encrypted_output))

# Reshape the decrypted output to match the shape of the torch output tensor
decrypted_output_tensor = torch.tensor(decrypted_output).reshape(output_tensor.shape)

# Verify correctness by comparing the decrypted output tensor with the torch output tensor
print(torch.allclose(decrypted_output_tensor, output_tensor))
