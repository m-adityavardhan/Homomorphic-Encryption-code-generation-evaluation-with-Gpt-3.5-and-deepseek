# Import necessary libraries
import torch
import tenseal as ts

# Define the input, weight, bias, and output tensors from torch testcases
input_data = torch.tensor([[1.0]*10]*10).unsqueeze(0).unsqueeze(0)  # single-channel 10x10 input
weight = torch.tensor([[1.0]*3]*3).unsqueeze(0).unsqueeze(0)  # 3x3 kernel
bias = torch.tensor([0.0])  # bias
output_data = torch.nn.functional.conv2d(input_data, weight, bias)

# Encrypt the input data using TenSEAL CKKS
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
encryptor = ts.Encryptor(context, context.public_key())
input_encrypted = ts.CKKSVector(context, input_data.flatten().tolist())
input_encrypted.encrypt(encryptor)

# Apply convolution using TenSEAL CKKS
weight_encrypted = ts.CKKSVector(context, weight.flatten().tolist())
output_encrypted = input_encrypted.conv2d_im2col(weight_encrypted, 10, 10, 3, 3)

# Decrypt the output data
decryptor = ts.Decryptor(context, context.secret_key())
output_decrypted = output_encrypted.decrypt(decryptor)

# Verify decrypted result equals output from torch
output_decrypted_tensor = torch.tensor(output_decrypted).view(1, 1, 8, 8)  # output size will be 8x8 due to convolution
assert torch.allclose(output_decrypted_tensor, output_data[:, :, :8, :8], atol=1e-3)

# Print decrypted output for verification
print("Decrypted Output:")
print(output_decrypted_tensor)
