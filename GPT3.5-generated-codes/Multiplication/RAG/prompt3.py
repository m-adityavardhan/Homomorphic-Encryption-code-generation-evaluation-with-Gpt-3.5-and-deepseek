# Import necessary libraries
import tenseal as ts

# Define the plain vectors
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Create a TenSEAL context with appropriate parameters
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
# Encrypt the plain vectors
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Perform the multiplication on the encrypted vectors
result = enc_vec1 * enc_vec2

# Decrypt the result
decrypted_result = result.decrypt()

# Print the decrypted result
print(f"Result: {decrypted_result}")
