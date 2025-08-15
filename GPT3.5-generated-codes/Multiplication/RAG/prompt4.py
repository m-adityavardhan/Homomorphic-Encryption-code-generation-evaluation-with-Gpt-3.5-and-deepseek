import tenseal as ts
import numpy as np

# Initialize context and encryption parameters
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
# Define plaintext vectors
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Encrypt plaintext vectors
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Perform repeated multiplications on ciphertexts
result = enc_vec1
for _ in range(10):  # Perform 10 multiplications
    result *= enc_vec2

# Decrypt the result
decrypted_result = result.decrypt()

# Calculate expected result for comparison
expected = [v1 * v2 for v1, v2 in zip(plain_vec1, plain_vec2)]

# Check if decrypted result is close to expected result
is_close = np.allclose(decrypted_result, expected, rtol=1e-1)

# Print the decrypted result
print(f"Result: {decrypted_result}")
