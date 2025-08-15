# Importing required libraries
import tenseal as ts
import numpy as np
import torch

# Creating tensors using PyTorch
A = torch.randn(10, 10)
B = torch.mm(A, A.t()) # Making it symmetric to mimic a square matrix
print("Pytorch Matrix: \n", B)

# Converting these into NumPy arrays because Tenseal works on Numpy Arrays
A = A.numpy()
B = B.numpy()

# Initializing context for TenSEAL
context = ts.Context(ts.SCHEME_TYPE.BFV, poly_modulus_degree=4096, plain_modulus=8192)
context.global_scale = 2 ** 30
public_key = context.make_public_key()
encryptor = ts.Encryptor(context, public_key)
evaluator = ts.Evaluator(context)
cipher_a = encryptor.encrypt(A)
cipher_b = encryptor.encrypt(B)
result = evaluator.multiply_plain(cipher_a, cipher_b)
decrypted_result = ts.Decryptor(context, private_key).decrypt(result)

print("\nTenSEAL Result:\n", decrypted_result)
