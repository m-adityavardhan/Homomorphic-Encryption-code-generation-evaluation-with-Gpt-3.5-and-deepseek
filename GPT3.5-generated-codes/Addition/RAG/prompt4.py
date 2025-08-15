import tenseal as ts
import numpy as np
# Initialize the context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
# Define the plain vectors
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Encrypt the plain vectors
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Add the encrypted vectors
result = enc_vec1 + enc_vec2

# Decrypt the result
decrypted_result = result.decrypt()

# Define the expected result
expected = [v1 + v2 for v1, v2 in zip(plain_vec1, plain_vec2)]

# Check if the decrypted result is close to the expected result
is_close = np.allclose(decrypted_result, expected, rtol=1e-1)
