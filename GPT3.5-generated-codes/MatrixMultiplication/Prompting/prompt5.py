# To perform matrix multiplication under CKKS in TenSEAL, we can follow these steps:

# 1. Import necessary libraries:
# ```python
# import tenseal as ts
# import numpy as np
# ```

# 2. Initialize the context and CKKS encoder:
# ```python
# context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
# encoder = ts.encoder.CKKSEncoder(context)
# ```

# 3. Generate the input matrices A and B:
# ```python
# A = np.random.rand(10, 10)
# B = np.random.rand(10, 10)
# ```

# 4. Encrypt the input matrices:
# ```python
# encrypted_A = [encoder.encode(row) for row in A]
# encrypted_B = [encoder.encode(row) for row in B]
# ```

# 5. Perform matrix multiplication:
# ```python
# encrypted_result = [context.encryptor.encrypt_zero() for _ in range(10)]
# for i in range(10):
#     for j in range(10):
#         encrypted_result[i] += encrypted_A[i] * encrypted_B[j]
# ```

# 6. Decrypt the result:
# ```python
# result = np.array([encoder.decode(context.decryptor.decrypt(enc)) for enc in encrypted_result])
# ```

# 7. Verify correctness with Python data:
# ```python
# # Verify correctness by comparing with numpy matrix multiplication
# expected_result = np.matmul(A, B)
# print("Expected result:")
# print(expected_result)
# print("\nComputed result:")
# print(result)
# ```

# Final code:
# ```python
import tenseal as ts
import numpy as np

# Initialize context and encoder
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
encoder = ts.encoder.CKKSEncoder(context)

# Generate input matrices A and B
A = np.random.rand(10, 10)
B = np.random.rand(10, 10)

# Encrypt input matrices
encrypted_A = [encoder.encode(row) for row in A]
encrypted_B = [encoder.encode(row) for row in B]

# Perform matrix multiplication
encrypted_result = [context.encryptor.encrypt_zero() for _ in range(10)]
for i in range(10):
    for j in range(10):
        encrypted_result[i] += encrypted_A[i] * encrypted_B[j]

# Decrypt the result
result = np.array([encoder.decode(context.decryptor.decrypt(enc)) for enc in encrypted_result])

# Verify correctness with Python data
expected_result = np.matmul(A, B)
print("Expected result:")
print(expected_result)
print("\nComputed result:")
print(result)
