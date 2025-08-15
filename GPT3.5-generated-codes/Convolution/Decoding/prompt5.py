# Import necessary libraries
import tenseal as ts
import numpy as np

# Define the parameters
input_shape = (4, 4)
weight_shape = (2, 2)
bias = 1

# Create the context and keys
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2 ** 40
public_key, secret_key = context.keygen()

# Encrypt the input, weight, and bias
input_data = np.random.rand(*input_shape)
weight_data = np.random.rand(*weight_shape)
input_encrypted = ts.ckks_vector(context, public_key, input_data.flatten())
weight_encrypted = ts.ckks_vector(context, public_key, weight_data.flatten())
bias_encrypted = ts.ckks_vector(context, public_key, [bias])

# Perform the convolution
output_encrypted = ts.conv2d(input_encrypted, weight_encrypted, bias_encrypted, input_shape, weight_shape)

# Decrypt the output
output = output_encrypted.decrypt(secret_key).reshape((3, 3))

# Verify correctness vs. output
# Perform the convolution using numpy
output_np = np.zeros((3, 3))
for i in range(3):
    for j in range(3):
        output_np[i, j] = np.sum(input_data[i:i+2, j:j+2] * weight_data) + bias

# Check if the output matches
print("Output matches:", np.allclose(output, output_np))
