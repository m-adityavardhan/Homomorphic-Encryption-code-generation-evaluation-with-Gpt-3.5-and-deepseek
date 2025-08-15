# Import necessary libraries
import numpy as np
import tenseal as ts

# Define input, weight, and bias
input_data = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
weight_data = np.array([[1, 0, 1], [0, 1, 0], [1, 0, 1]])
bias_data = np.array([1])

# Encrypt input, weight, and bias
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
encryptor = ts.ckks_ckks_encoder(context)
input_encrypted = encryptor.encode(input_data.flatten())
weight_encrypted = encryptor.encode(weight_data.flatten())
bias_encrypted = encryptor.encode(bias_data)

# Perform convolution
convolution_result = input_encrypted.conv2d_im2col(weight_encrypted, 3, 1, 0, 1, 1)

# Add bias
convolution_result += bias_encrypted

# Decrypt result
decryptor = ts.ckks_ckks_encoder(context)
decrypted_result = decryptor.decode(convolution_result)

# Compare decrypted result to output
output = np.array([[6, 8, 6], [12, 14, 12], [18, 20, 18]])
print("Decrypted result:")
print(decrypted_result)
print("Output:")
print(output)
