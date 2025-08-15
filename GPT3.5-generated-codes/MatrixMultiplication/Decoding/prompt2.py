# Import necessary libraries
import numpy as np
import tenseal as ts

# Define the dimensions of the matrices
n = 10
m = 10
l = 10

# Generate random matrices A and B
A = np.random.rand(n, m)
B = np.random.rand(m, l)
C = np.dot(A, B)

# Create TenSEAL context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2 ** 40
context.generate_galois_keys()

# Create encryption parameters and encrypt matrices A and B
encryptor = ts.Encryptor(context.public_key())
encoder = ts.CKKSEncoder(context)
A_encrypted = ts.Ciphertext(context)
B_encrypted = ts.Ciphertext(context)
encoder.encode(A.flatten(), scale=context.global_scale).encrypt(encryptor, A_encrypted)
encoder.encode(B.flatten(), scale=context.global_scale).encrypt(encryptor, B_encrypted)

# Perform matrix multiplication using beam search
result_encrypted = ts.beam_search_matrix_multiply(A_encrypted, B_encrypted, n, m, l)

# Decrypt the result
decryptor = ts.Decryptor(context.secret_key())
result_plain = result_encrypted.decrypt(decryptor, encoder)

# Compare the decrypted result to the original matrix C
result_matrix = np.array(result_plain).reshape(n, l)
error = np.linalg.norm(C - result_matrix)

print("Error:", error)
