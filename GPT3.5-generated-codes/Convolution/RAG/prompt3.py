import torch
import tenseal as ts
import numpy as np

# Encrypted convolution
# Flatten the input and encrypt
enc_input = ts.ckks_vector(context, flat_input)

# Apply convolution operation: input * kernel + bias
enc_kernel = ts.ckks_vector(context, kernel_tensor.view(-1))
enc_bias = ts.ckks_vector(context, bias)

# Partial sums
partial_sum = enc_input.dot(enc_kernel)
partial_sum += enc_bias

# Multiply
enc_result = partial_sum.square()

# Final decryption
decrypted = enc_result.decrypt()
decrypted = np.array(decrypted).reshape(expected_output.shape)

# Compare decrypted result with expected output
is_close = np.allclose(decrypted, expected_output, rtol=1e-1)
