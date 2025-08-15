# Import necessary libraries
import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, 8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
# Generate encryption keys

# Define matrices A and B
A = [[1.0 if i == j else 0.0 for j in range(10)] for i in range(10)]
B = [[1.0 if i == j else 0.0 for j in range(10)] for i in range(10)]

# Encrypt matrices A and B
encrypted_A = ts.ckks_vector(context, A)
encrypted_B = ts.ckks_vector(context, B)

# Perform homomorphic matrix multiplication
encrypted_C = encrypted_A.dot(encrypted_B)

# Decrypt the result
C = encrypted_C.decrypt()

# Verify the result by performing regular matrix multiplication
C_verify = [[sum(A[i][k] * B[k][j] for k in range(10)) for j in range(10)] for i in range(10)]

# Check if the decrypted product matches C = A @ B
assert C == C_verify

print("Homomorphic matrix multiplication successful!")
