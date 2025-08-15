import tenseal as ts
from numpy import random
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2**30
print("Global scale: ", context.global_scale)
# Create two vectors A and B using TensorSeal's encrypt function
def create_matrix():
    # Generating a random 10x10 matrix
    A = [random.randint(-5, high=5, size=(10)) for _ in range(10)]
    B = [random.randint(-5, high=5, size=(10)) for _ in range(10)]
    
    return A, B

A, B = create_matrix()
encrypted_A = [context.encrypt(a) for a in A]
encrypted_B = [context.encrypt(b) for b in B]
"""Your task is to complete this part by adding the actual computation of encrypted_C = A @ B where '@' denotes matrix multiplication."""
encrypted_C = []
for i in range(len(encrypted_A)):
    sum_vector = context.encrypt(0)
    for j in range(len(encrypted_B[i])):
        product_vector = context.square(encrypted_A[i]) * encrypted_B[j][i]
        sum_vector += product_vector
    encrypted_C.append(sum_vector)

decrypted_C = [context.decrypt(c) for c in encrypted_C]

"""Checking if decryption matches original calculation"""
original_C = [[sum([A[i][k]*B[k][j] for k in range(len(A))]) for j in range(len(B[0])) ] for i in range(len(A))]
assert all(all(approx(o, d, 1e-4) for o, d in zip(row_orig, row_decr)) for row_orig, row_decr in zip(original_C, decrypted_C)), "Decryption does not match original calculation!"
print('Matrix Multiplication Successful')
