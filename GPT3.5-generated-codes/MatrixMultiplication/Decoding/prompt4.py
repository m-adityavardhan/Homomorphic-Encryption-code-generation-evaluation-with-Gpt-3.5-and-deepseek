# Import necessary libraries
import numpy as np
import tenseal as ts

# Define the dimensions of the matrices
dim = 10

# Generate random matrices A and B
A = np.random.rand(dim, dim)
B = np.random.rand(dim, dim)

# Encrypt matrices A and B
context = ts.context(ts.SCHEME_TYPE.CKKS, dim=dim)
context.global_scale = 2**40
context.generate_galois_keys()
A_encrypted = ts.ckks_vector(context, A.flatten())
B_encrypted = ts.ckks_vector(context, B.flatten())

# Perform matrix multiplication using top-k sampling
C_encrypted = A_encrypted.dot(B_encrypted)

# Decrypt the result
C = np.array(C_encrypted.decrypt()).reshape(dim, dim)

# Compare the result with the actual matrix multiplication
C_actual = np.dot(A, B)

# Check if the result matches the actual matrix multiplication
if np.allclose(C, C_actual):
    print("Matrix multiplication successful!")
else:
    print("Matrix multiplication failed.")
