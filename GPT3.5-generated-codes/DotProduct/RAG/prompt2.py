import tenseal as ts
import numpy as np
# Create a TenSEAL context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2**40
context.generate_galois_keys()

# Define the plain vectors
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Encrypt the plain vectors
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Perform element-wise multiplication
product = enc_vec1 * enc_vec2

# Sum the elements of the product vector
result = product.sum()

# Decrypt the result
decrypted_result = result.decrypt()

# Calculate the expected dot product
expected = sum(v1 * v2 for v1, v2 in zip(plain_vec1, plain_vec2))

# Check if the decrypted result is close to the expected dot product
is_close = np.isclose(decrypted_result[0], expected, rtol=1e-1)

# Print the decrypted result and the comparison result
print("Decrypted Result:", decrypted_result[0])
print("Is Close to Expected:", is_close)
