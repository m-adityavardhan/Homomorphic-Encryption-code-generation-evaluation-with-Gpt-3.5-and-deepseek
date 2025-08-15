import tenseal as ts
import numpy as np
import torch
# Create Tensor objects that will be used to create Polynomial Modulus Degree (POLY_MODULUS_DEGREE).
poly_mod = [60] * 42 # This is just an arbitrary choice; we can choose anything here.
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_mod)
context.global_scale = 2 ** 30
print("Global Scale: ", context.global_scale)
encryptor = ts.Encryptor(context)
evaluator = ts.Evaluator(context)
decryptor = ts.Decryptor(context)
# Generate random vectors using PyTorch's normal distribution function
vecA = torch.randn([10])
vecB = torch.randn([10])
# Encode these tensors into encrypted form using Tenseal encryptor object
ciphertextA = encryptor.encrypt(vecA)
ciphertextB = encryptor.encrypt(vecB)
# Perform Matrix Multiplication on encrypted data
result = evaluator.multiply_plain(ciphertextA, ciphertextB)
# Decryption back to plain text
resVec = decryptor.decrypt(result)
print('Result Vector:\n', resVec)
