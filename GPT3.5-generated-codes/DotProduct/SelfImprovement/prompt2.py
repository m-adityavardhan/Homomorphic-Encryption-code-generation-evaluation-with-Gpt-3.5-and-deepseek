
# Import necessary libraries
import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Generate encryption keys
context.global_scale = 2**40
context.generate_galois_keys()

# Define input vectors
vector_a = [1.0, 2.0, 3.0, 4.0]
vector_b = [5.0, 6.0, 7.0, 8.0]

# Encrypt input vectors
enc_vector_a = ts.ckks_vector(context, vector_a)
enc_vector_b = ts.ckks_vector(context, vector_b)

# Compute dot product of encrypted vectors
enc_result = enc_vector_a.dot(enc_vector_b)

# Decrypt the result
result = enc_result.decrypt()

# Verify result
expected_result = sum([vector_a[i] * vector_b[i] for i in range(len(vector_a))])

print("Result: ", result)
print("Expected result: ", expected_result)
