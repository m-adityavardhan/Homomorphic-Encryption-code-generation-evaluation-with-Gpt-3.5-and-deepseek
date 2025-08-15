import tenseal as ts
import numpy as np

# Set up TenSEAL context and CKKS parameters
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Generate encryption keys
context.global_scale = 2**40
context.generate_galois_keys()

# Define the vectors to be encrypted
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Encrypt the vectors
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Perform addition on the encrypted vectors
enc_result = enc_vec1 + enc_vec2

# Decrypt the result
decrypted_result = enc_result.decrypt()

# Compute the expected result
expected = [v1 + v2 for v1, v2 in zip(plain_vec1, plain_vec2)]

# Check correctness by comparing decrypted result with expected result
is_close = np.allclose(decrypted_result, expected, rtol=1e-1)

# Print the decrypted result and whether it matches the expected result
print(f"Decrypted Result: {decrypted_result}")
print(f"Is result close to expected: {is_close}")
