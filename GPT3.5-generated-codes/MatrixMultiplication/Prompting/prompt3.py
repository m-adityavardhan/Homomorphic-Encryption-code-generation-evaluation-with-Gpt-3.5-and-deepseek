# Import necessary libraries
import tenseal as ts
import numpy as np

# Define the shape of the matrices
shape = (10, 10)

# Generate the encryption context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Generate the encryption keys
context.global_scale = 2**40
context.generate_galois_keys()

# Generate the plaintext matrices A and B
A = np.random.rand(*shape)
B = np.random.rand(*shape)

# Encrypt the plaintext matrices
enc_A = ts.ckks_vector(context, A.flatten())
enc_B = ts.ckks_vector(context, B.flatten())

# Perform the matrix multiplication
enc_C = enc_A.dot(enc_B)

# Decrypt the result
C = enc_C.decrypt()

# Compute the reference result
ref_C = np.dot(A, B)

# Check the correctness of the result
assert np.allclose(C, ref_C)

# Print the result
print("Result of matrix multiplication:")
print(C)

