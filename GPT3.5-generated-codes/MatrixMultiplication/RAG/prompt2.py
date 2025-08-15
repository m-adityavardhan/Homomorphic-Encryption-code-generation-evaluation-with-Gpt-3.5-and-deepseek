import numpy as np
import tenseal as ts

# Define the matrix and plain vector
matrix = [
    [1.0, 2.0, 3.0],
    [4.0, 5.0, 6.0],
    [7.0, 8.0, 9.0]
]
plain_vec = [2.0, 1.0, 3.0]

# Create TenSEAL context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2**40
context.generate_galois_keys()

# Encrypt the plain vector
enc_vec = ts.ckks_vector(context, plain_vec)

# Perform matrix multiplication using TenSEAL
cipher_rows = []
for row in matrix:
    row_enc = ts.ckks_vector(context, row)
    row_sum_cipher = (enc_vec * row_enc).sum()
    cipher_rows.append(row_sum_cipher)

# Decrypt the result
result = [row.decrypt() for row in cipher_rows]
print(result)
