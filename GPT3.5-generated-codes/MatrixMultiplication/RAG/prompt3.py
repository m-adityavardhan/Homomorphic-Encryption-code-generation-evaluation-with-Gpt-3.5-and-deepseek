# Import necessary libraries
import numpy as np
import tenseal as ts

# Define the matrix
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Define the plain vector
plain_vec = [2.0, 1.0, 3.0]

# Initialize the TenSEAL context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2 ** 40
context.generate_galois_keys()

# Encrypt the plain vector
enc_vec = ts.ckks_vector(context, plain_vec)

# Initialize a list to store the encrypted rows
cipher_rows = []

# Encrypt each row of the matrix and perform homomorphic matrix multiplication
for row in matrix:
    enc_row = ts.ckks_vector(context, row)
    row_sum_cipher = (enc_vec * enc_row).sum()
    cipher_rows.append(row_sum_cipher)

# Decrypt the final result
decrypted_result = [c.decrypt()[0] for c in cipher_rows]

# Verify correctness by comparing with expected result
expected = np.dot(np.array(matrix), np.array(plain_vec)).tolist()
print("Expected result:", expected)
print("Decrypted result:", decrypted_result)

