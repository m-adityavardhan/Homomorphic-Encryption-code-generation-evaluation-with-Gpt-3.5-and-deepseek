# Import necessary libraries
import tenseal as ts
import numpy as np

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
# Define the plain vectors
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Encrypt the plain vectors
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Compute the dot product
product = enc_vec1 * enc_vec2

# Sum the elements of the dot product
result = product.sum()

# Decrypt the result
result_plain = result.decrypt()

# Compute the expected result using numpy
expected = sum(v1 * v2 for v1, v2 in zip(plain_vec1, plain_vec2))

# Print the results
print("Computed result:", result_plain)
print("Expected result:", expected)
