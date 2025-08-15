# Import necessary libraries
import torch
import tenseal as ts

# Initialize the TenSEAL context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2**40
context.generate_galois_keys()

# Define the input data
input_data = torch.randn(1, 1, 10, 10)

# Encrypt the input data
enc_input_data = ts.ckks_vector(context, input_data)

# Define the convolution filter
filter_data = torch.randn(1, 1, 3, 3)

# Encrypt the filter data
enc_filter_data = ts.ckks_vector(context, filter_data)

# Perform the convolution operation
enc_output_data = enc_input_data.conv2d(enc_filter_data, 1, 1)

# Add bias to the output
bias = torch.randn(1, 1, 10, 10)
enc_bias = ts.ckks_vector(context, bias)
enc_output_data += enc_bias

# Finalize the result
enc_output_data = enc_output_data.decrypt()

# Compare with torch output
output_data = torch.nn.functional.conv2d(input_data, filter_data, bias=bias, padding=1)
print("Decrypted output matches torch output:", torch.allclose(enc_output_data, output_data))
