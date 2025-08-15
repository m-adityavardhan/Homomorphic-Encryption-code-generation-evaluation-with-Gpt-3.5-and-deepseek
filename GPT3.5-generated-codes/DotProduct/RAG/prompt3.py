import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()

# Define plain vectors
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Encrypt plain vectors
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Perform homomorphic dot product
product = enc_vec1 * enc_vec2

# Decrypt the result
result = product.decrypt()

# Calculate expected result
expected = sum(v1 * v2 for v1, v2 in zip(plain_vec1, plain_vec2))

# Print the result
print("Expected Result:", expected)
print("Homomorphic Result:", result)
