
import tenseal as ts
# Original code snippet demonstrating windowed operations akin to convolution
dot_sum += flat_input[index] * kernel_2d[ki, kj].item()

# TenSEAL snippet with a 3x3 kernel on 10x10 input
context = ts.Context()
context.generate_galois_keys()
enc_input = ts.ckks_vector(context, flat_input)
kernel = [[1, 1, 1], [1, 1, 1], [1, 1, 1]]
enc_kernel = ts.ckks_vector(context, kernel)
encrypted_result = enc_input.conv2d_im2col(enc_kernel, 10, 10, 3, 3)

# Syntax differences:
# - Use of TenSEAL's ckks_vector for encrypted vectors
# - conv2d_im2col method for performing convolution with a specified kernel size

# Testing correctness
decrypted_result = encrypted_result.decrypt()
expected_output = torch.nn.functional.conv2d(input_tensor, kernel_tensor, bias=bias)
assert torch.allclose(decrypted_result, expected_output, atol=1e-2)

