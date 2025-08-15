import torch
import tenseal as ts

# Create a context and keys
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
public_key, secret_key = context.keygen()

# Generate a 10x10 input tensor and a 3x3 kernel tensor
input_data = torch.randn(10, 10)
kernel_data = torch.randn(3, 3)

# Encrypt the input data and kernel
encrypted_input = ts.ckks_vector(context, input_data.flatten())
encrypted_kernel = ts.ckks_vector(context, kernel_data.flatten())

# Perform the convolution operation
encrypted_result = encrypted_input.conv2d_im2col(encrypted_kernel, 3, 3)

# Add bias term
bias = torch.randn(1)
encrypted_bias = ts.ckks_vector(context, bias)

encrypted_result += encrypted_bias

# Decrypt the result
decrypted_result = encrypted_result.decrypt(secret_key)

# Compare with torch output
input_tensor = input_data.unsqueeze(0).unsqueeze(0)
kernel_tensor = kernel_data.unsqueeze(0).unsqueeze(0)
torch_result = torch.nn.functional.conv2d(input_tensor, kernel_tensor, bias=bias, padding=1)

print("Decrypted result:")
print(decrypted_result)
print("Torch result:")
print(torch_result.squeeze().detach().numpy())
