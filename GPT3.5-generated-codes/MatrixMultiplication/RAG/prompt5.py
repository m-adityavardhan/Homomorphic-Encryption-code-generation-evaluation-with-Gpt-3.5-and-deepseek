# Import necessary libraries
import numpy as np
import tenseal as ts

# Define the plaintext vector
plain_vec = [2.0, 1.0, 3.0]

# Create a TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Encrypt the plaintext vector
enc_vec = ts.ckks_vector(context, plain_vec)

# Define the matrix for multiplication
matrix = [
    [1.0, 2.0, 3.0],
    [4.0, 5.0, 6.0],
    [7.0, 8.0, 9.0]
]

# Initialize an empty list to store the encrypted row sums
cipher_rows = []

# Perform matrix multiplication
for row in matrix:
    # Compute the row sum cipher
    row_sum_cipher = (enc_vec * row).sum()
    cipher_rows.append(row_sum_cipher)

# Decrypt the result
decrypted_result = [c.decrypt()[0] for c in cipher_rows]

# Perform the matrix multiplication using numpy for comparison
expected = np.dot(np.array(matrix), np.array(plain_vec)).tolist()

# Print the decrypted result and the expected result
print("Decrypted result:", decrypted_result)
print("Expected result:", expected)
