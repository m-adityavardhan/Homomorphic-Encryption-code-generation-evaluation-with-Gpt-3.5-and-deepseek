import numpy as np
import torch
import tenseal as ts

# Define the encrypted_conv2d_single function
def encrypted_conv2d_single(context, input_tensor, kernel_tensor, bias):
    # Flatten the input and encrypt
    flat_input = input_tensor.flatten().tolist()
    enc_input = ts.ckks_vector(context, flat_input)
    
    # Perform 2D convolution using TenSEAL
    result = []
    for i in range(8):
        for j in range(8):
            # Extract the 3x3 input patch
            input_patch = input_tensor[0, i:i+3, j:j+3].flatten().tolist()
            enc_patch = ts.ckks_vector(context, input_patch)
            
            # Perform element-wise multiplication and addition
            enc_result_patch = enc_patch * kernel_tensor
            enc_result_patch += bias
            
            # Decrypt the result patch and add it to the final result
            decrypted_patch = enc_result_patch.decrypt()
            result.append(decrypted_patch)
    
    # Convert the result to a numpy array
    result = np.array(result).reshape(8, 8)
    
    return result

# Test the encrypted_conv2d_single function
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
input_tensor = torch.randn(1, 10, 10)
kernel_tensor = torch.randn(1, 3, 3)
bias = torch.randn(1)

# Encrypt the kernel tensor and bias
enc_kernel = ts.ckks_vector(context, kernel_tensor.flatten().tolist())
enc_bias = ts.ckks_vector(context, [bias.item()])

# Perform encrypted convolution
encrypted_result = encrypted_conv2d_single(context, input_tensor, enc_kernel, enc_bias)

# Decrypt the result for comparison with PyTorch's output
decrypted_result = encrypted_result.decrypt()

# Compare decrypted result with PyTorch's output
expected_output = torch.nn.functional.conv2d(input_tensor, kernel_tensor, bias=bias)
is_close = np.allclose(decrypted_result, expected_output[0, 0].numpy(), rtol=1e-1)

print("Is the decrypted result close to PyTorch's output?", is_close)
