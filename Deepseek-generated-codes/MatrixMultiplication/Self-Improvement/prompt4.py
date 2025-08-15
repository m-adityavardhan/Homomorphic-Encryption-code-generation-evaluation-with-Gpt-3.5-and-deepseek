import tenseal as ts
from numpy.random import randint
import numpy as np

# Initialize context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2 ** 30

# Generate keys
public_key = context.make_public_key()
secret_key = context.make_secret_key()

# Encrypt two random matrices A and B
A = [randint(-5, high=5, size=(10,)) for _ in range(10)]
B = [randint(-5, high=5, size=(10,)) for _ in range(10)]
enc_A = [ts.ckks_vector(context, a) for a in A]
enc_B = [ts.ckks_vector(context, b) for b in B]

# Perform multiplication
result = []
for i in range(len(enc_A)):
    temp = enc_A[i].dot(enc_B[i]) * (1/10) # dot product and scaling
    result.append(temp)
    
final_res = sum(result)  

# Decryption
dec_res = final_res.decrypt()

print("Decrypted Result:\n", list(map(lambda x : round(x), dec_res)))

# Verification using Numpy's matmul function
np_res = np.matmul(A, B)
print("\nNumpy MatMul Result:\n", np_res)
assert np.allclose(dec_res, np_res), "Results do not match!"
