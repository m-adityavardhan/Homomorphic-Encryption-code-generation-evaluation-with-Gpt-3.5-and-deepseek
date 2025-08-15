# Import necessary libraries
import tenseal as ts
import torch

# Create the input tensor
input_data = torch.randn(1, 1, 10, 10)

# Create the filter tensor
filter_data = torch.randn(1, 1, 3, 3)

# Encrypt the input and filter tensors
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
input_encrypted = ts.ckks_vector(context, input_data.view(-1).tolist())
filter_encrypted = ts.ckks_vector(context, filter_data.view(-1).tolist())

# Perform the convolution
result_encrypted = input_encrypted.conv2d_im2col(filter_encrypted, 10)

# Decrypt the result
try:
    result_decrypted = torch.tensor(result_encrypted.decrypt()).view(1, 1, 8, 8)
except Exception as e:
    print(f"Decryption error: {e}")

# Compare with torch output
torch_result = torch.nn.functional.conv2d(input_data, filter_data)
print(torch_result)
print(result_decrypted)
