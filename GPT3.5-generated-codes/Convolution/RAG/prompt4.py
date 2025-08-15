# Import necessary libraries
import torch
import tenseal as ts

# Function for encrypted 2D convolution using TenSEAL
def encrypted_conv2d_single(context, input_tensor, kernel_tensor, bias):
    input_2d = input_tensor[0, 0]
    kernel_2d = kernel_tensor[0, 0]

    kh, kw = kernel_2d.shape
    h, w = input_2d.shape

    # Create ciphertexts for input and kernel
    input_ct = ts.im2col_encoding(context, input_2d, kh, kw)
    kernel_ct = ts.im2col_encoding(context, kernel_2d, kh, kw)

    # Perform encrypted convolution
    conv_ct = input_ct.dot(kernel_ct)
    
    # Decrypt the result and reshape to match expected output shape
    decrypted_result = ts.col2im_decoding(context, conv_ct, h, w)
    
    # Add bias to the decrypted result
    decrypted_result += bias
    
    return decrypted_result

# Example usage
# Create TenSEAL context
context = ts.Context()
context.generate_galois_keys()

# Create input and kernel tensors
input_tensor = torch.randn(1, 1, 5, 5)
kernel_tensor = torch.randn(1, 1, 3, 3)
bias = 0

# Encrypt input and kernel tensors
encrypted_result = encrypted_conv2d_single(context, input_tensor, kernel_tensor, bias)

# Decrypt the result and compare with expected output
expected_output = torch.nn.functional.conv2d(input_tensor, kernel_tensor, bias=bias)
print("Expected Output:")
print(expected_output)
print("Decrypted Result:")
print(encrypted_result.decrypt())
