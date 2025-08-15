import torch
import tenseal as ts

# Define the CKKS context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Define input tensor, kernel tensor, and bias
input_tensor = torch.tensor([[1.0, 2.0, 3.0],
                              [4.0, 5.0, 6.0],
                              [7.0, 8.0, 9.0]])

kernel_tensor = torch.tensor([[0.1, 0.2, 0.3],
                               [0.4, 0.5, 0.6],
                               [0.7, 0.8, 0.9]])

bias = 0.1

# Define the encrypted convolution function
def encrypted_conv2d_single(context, input_tensor, kernel_tensor, bias):
    # Encrypt input tensor
    encrypted_input = ts.ckks_vector(context, input_tensor.flatten().tolist())

    # Encrypt kernel tensor
    encrypted_kernel = ts.ckks_vector(context, kernel_tensor.flatten().tolist())

    # Encrypt bias
    encrypted_bias = ts.ckks_vector(context, [bias])

    # Initialize result vector
    result = ts.ckks_vector(context, [0.0])

    # Perform convolution
    for i in range(3):
        for j in range(3):
            patch = encrypted_input[i:i+3, j:j+3]
            dot_product = patch.dot(encrypted_kernel)
            result += dot_product

    # Add bias
    result += encrypted_bias

    return result

# Perform encrypted convolution
encrypted_output = encrypted_conv2d_single(context, input_tensor, kernel_tensor, bias)

# Decrypt the result
decrypted_output = encrypted_output.decrypt()

# Convert decrypted output to PyTorch tensor
output_tensor = torch.tensor(decrypted_output).reshape(3, 3)

# Compare with expected output from PyTorch convolution
expected_output = torch.nn.functional.conv2d(input_tensor.unsqueeze(0).unsqueeze(0), kernel_tensor.unsqueeze(0).unsqueeze(0), bias=torch.tensor([bias]))
print("Expected Output:")
print(expected_output[0][0])
print("Decrypted Output:")
print(output_tensor)
