# Import the necessary library
import tenseal as ts
import numpy as np
# Create a TenSEAL context with CKKS scheme and specific parameters
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)

# Generate encryption keys for the context
context.global_scale = 2**40
context.generate_galois_keys()

# Define two plaintext vectors
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Encrypt the plaintext vectors into ciphertext vectors
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Perform homomorphic addition on the encrypted vectors
result = enc_vec1 + enc_vec2

# Decrypt the result to get the plaintext vector
decrypted_result = result.decrypt()

# Compute the expected result by adding the plaintext vectors
expected = [v1 + v2 for v1, v2 in zip(plain_vec1, plain_vec2)]

# Check if the decrypted result is close to the expected result
is_close = np.allclose(decrypted_result, expected, rtol=1e-1)

# Print the decrypted result and whether it matches the expected result
print("Decrypted result:", decrypted_result)
print("Is close to expected result:", is_close)