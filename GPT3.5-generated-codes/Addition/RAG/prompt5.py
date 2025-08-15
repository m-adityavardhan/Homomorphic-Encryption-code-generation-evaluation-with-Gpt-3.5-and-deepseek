import tenseal as ts
import numpy as np

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
# Define two plaintext vectors
plain_vec1 = [1.1, 2.2, 3.3, 4.4]
plain_vec2 = [5.5, 6.6, 7.7, 8.8]

# Encrypt the plaintext vectors
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Perform addition on the encrypted vectors
result = enc_vec1 + enc_vec2

# Decrypt the result
decrypted_result = result.decrypt()

# Define the expected result for comparison
expected = [v1 + v2 for v1, v2 in zip(plain_vec1, plain_vec2)]

# Print the decrypted result
print(f"Result: {decrypted_result}")

# Check if the decrypted result is close to the expected result
is_close = np.allclose(decrypted_result, expected, rtol=1e-1)
print(f"Is result close to expected: {is_close}")
