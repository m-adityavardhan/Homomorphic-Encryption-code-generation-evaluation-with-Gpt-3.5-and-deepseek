# Import necessary libraries
import tenseal as ts
import numpy as np

# Load matrices A and B from Python testcases
A = np.random.rand(10, 10)
B = np.random.rand(10, 10)

# Create TenSEAL context and encrypt matrices A and B
context = ts.context(ts.SCHEME_TYPE.CKKS, 8192)
context.global_scale = 2**40
context.generate_galois_keys()
enc_A = ts.ckks_vector(context, A.flatten())
enc_B = ts.ckks_vector(context, B.flatten())

# Perform homomorphic matrix multiplication
enc_C = enc_A.dot(enc_B)

# Decrypt the result
C = enc_C.decrypt()

# Reshape decrypted result to a 10x10 matrix
C = np.array(C).reshape(10, 10)

# Compute the actual matrix multiplication of A and B
actual_result = A @ B

# Confirm correctness by comparing the decrypted result with the actual result
if np.allclose(C, actual_result, atol=1e-3):
    print("Homomorphic matrix multiplication successful!")
else:
    print("Homomorphic matrix multiplication failed.")
