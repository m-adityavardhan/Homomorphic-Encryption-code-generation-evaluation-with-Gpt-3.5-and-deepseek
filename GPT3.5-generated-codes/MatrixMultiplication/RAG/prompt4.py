import numpy as np
import tenseal as ts

# Create a context for CKKS scheme
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Create a CKKS vector from a plain vector
plain_vec = [2.0, 1.0, 3.0]
enc_vec = ts.ckks_vector(context, plain_vec)

# Define a matrix for matrix multiplication
matrix = [
    [1.0, 2.0, 3.0],
    [4.0, 5.0, 6.0],
    [7.0, 8.0, 9.0]
]

# Perform matrix multiplication using CKKS vectors
result = []
for row in matrix:
    row_sum_cipher = (enc_vec * ts.ckks_vector(context, row)).sum()
    result.append(row_sum_cipher.decrypt())

# Verify the result by comparing with numpy dot product
expected = np.dot(np.array(matrix), np.array(plain_vec)).tolist()
print("Expected result:", expected)
print("Decrypted result:", result)
