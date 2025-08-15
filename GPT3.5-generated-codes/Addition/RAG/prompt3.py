# Import the necessary library
import tenseal as ts

# Define the float arrays
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Create a TenSEAL context with appropriate parameters
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
# Create TenSEAL plain vectors from the float arrays
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)


# Encrypt the plain vectors
enc_vec1.encrypt()
enc_vec2.encrypt()

# Perform addition on the encrypted vectors
result = enc_vec1 + enc_vec2

# Decrypt the result
decrypted_result = result.decrypt()

# Expected result for comparison
expected = [v1 + v2 for v1, v2 in zip(plain_vec1, plain_vec2)]

# Check if the decrypted result is close to the expected result
is_close = np.allclose(decrypted_result, expected, rtol=1e-1)

# Print the decrypted result
print(f"Result: {decrypted_result}")
