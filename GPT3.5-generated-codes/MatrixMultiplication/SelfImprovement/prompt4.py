# Import necessary libraries
import numpy as np
import tenseal as ts

# Create a TenSEAL context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2**40
context.generate_galois_keys()

# Generate random 10x10 matrices A and B
A = np.random.rand(10, 10)
B = np.random.rand(10, 10)

# Encrypt matrices A and B as tensors
enc_A = ts.ckks_tensor(context, A)
enc_B = ts.ckks_tensor(context, B)

# Perform matrix multiplication using matmul
enc_result = enc_A.matmul(enc_B)

# Decrypt the result
try:
    result = enc_result.decrypt()
    C = np.dot(A, B)
    print("Decrypted result:")
    print(np.array(result))
    print("Original result:")
    print(C)
except Exception as e:
    print("Decryption error:", e)
