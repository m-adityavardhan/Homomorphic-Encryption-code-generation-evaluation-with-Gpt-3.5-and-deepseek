# Import necessary libraries
import numpy as np
import tenseal as ts

# Define the matrix
matrix = [
    [1.0, 2.0],
    [3.0, 4.0]
]

# Define the plain vector
plain_vec = [2.0, 1.0]

# Create a TenSEAL context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[40, 21, 21, 21, 21, 40]
)
context.global_scale = 2**21
context.generate_galois_keys()

# Encrypt the plain vector
enc_vec = ts.ckks_vector(context, plain_vec)

# Perform matrix multiplication using TenSEAL
cipher_rows = []
for row in matrix:
    row_enc_vec = ts.ckks_vector(context, row)
    row_sum_cipher = (enc_vec * row_enc_vec).sum()
    cipher_rows.append(row_sum_cipher)

# Decrypt the result
decrypted_result = [c.decrypt()[0] for c in cipher_rows]

# Compare with expected result using numpy
expected = np.dot(np.array(matrix), np.array(plain_vec)).tolist()

# Output the results
print("Expected result:", expected)
print("Decrypted result:", decrypted_result)
