
# Import necessary libraries
import tenseal as ts
import numpy as np

# Create a TenSEAL context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2 ** 40
context.generate_galois_keys()

# Define input, weight, and bias
input_data = np.random.rand(10, 10)
weight_data = np.random.rand(3, 3)
bias_data = np.random.rand(1)

# Encrypt input, weight, and bias
enc_input = ts.ckks_vector(context, input_data.flatten())
enc_weight = ts.ckks_matrix(context, weight_data)
enc_bias = ts.ckks_vector(context, bias_data)

# Perform convolution
output = ts.conv2d(enc_input, enc_weight, enc_bias, 10, 10, 3, 3)

# Decrypt and reshape output
output_data = output.decrypt()
output_data = np.array(output_data).reshape(8, 8)

# Print output for confirmation
print(output_data)
