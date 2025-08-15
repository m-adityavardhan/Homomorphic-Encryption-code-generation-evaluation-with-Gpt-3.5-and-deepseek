import tenseal as ts
from random import randint
import numpy as np
np.random.seed(42) # For reproducibility

# Generating two random matrices to multiply
A = [randint(-5,5) for _ in range(10)]
B = [randint(-5,5) for _ in range(10)]
C = np.dot(A, B)
print("Matrix Multiplication Result: ", C)

context = ts.Context()
context.set_galois_keys_cache('tenseal_galois_keys')
polynomial_modulus = 8192371776517197136713653622574534524866536555778173054735444967696953448989367589
context.generate_galois_keys(poly_mod=polynomial_modulus)

public_key = context.get_public_key()
encryptor = ts.Encryptor(context, public_key)

plaintext_a = ts.Plaintext([randint(-5,5) for _ in range(10)])
ciphertext_a = encryptor.encrypt(plaintext_a)

plaintext_b = ts.Plaintext([randint(-5,5) for _ in range(10)])
ciphertext_b = encryptor.encrypt(plaintext_b)

evaluator = ts.Evaluator(context)
result = evaluator.multiply_many(ciphertext_a, ciphertext_b)

decryptor = ts.Decryptor(context)
plaintext_result = decryptor.decrypt(result[0])

print("\nTop solution after Matrix Multiplication using TENSEAL:\n", plaintext_result[:10].tolist())
