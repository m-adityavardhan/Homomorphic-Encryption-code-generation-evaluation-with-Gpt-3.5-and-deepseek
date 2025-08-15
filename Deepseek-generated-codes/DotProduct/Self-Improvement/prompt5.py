# Importing required libraries
from tenseal import *
import numpy as np

# Setting up Tenseal context and key generator
context = Context(scheme_type=SchemeType.CKKS)
poly_modulus_degree = 8192
context.global_scale = 2 ** 30
context.generate_galois_keys()
encryptor = Encryptor(context, PublicKey(context))
evaluator = Evaluator(context)

# Generating random vectors 'a' & 'b' for encryption
np.random.seed(123456789) # For reproducibility
n = 10 # Vector size
a = np.random.uniform(-1, 1, n) + 0j
b = np.random.uniform(-1, 1, n) + 0j

# Converting to complex numbers if not already
if isinstance(a[0], float):
    a = [complex(x) for x in a]
if isinstance(b[0], float):
    b = [complex(x) for x in b]

# Creating plaintext polynomials from vectors 'a' & 'b'
plain_a = Plaintext(context, a)
plain_b = Plaintext(context, b)

# Encryption of plaintexts using encryptor object
cipher_a = encryptor.encrypt(plain_a)
cipher_b = encryptor.encrypt(plain_b)

# Dot Product computation on encrypted data
cipher_dotproduct = evaluator.multiply_many([cipher_a, cipher_b])
for i in range(len(a)-1):
    cipher_dotproduct = evaluator.add(cipher_dotproduct, cipher_dotproduct)

# Decryption of resultant cipher text back into vector form
dec_result = decryptor.decrypt(cipher_dotproduct)

print("Decrypted Result: ", dec_result[:n])

# Verification that decrypted result matches expected output
assert allclose(dec_result[:n], sum(i*j for i, j in zip(a, b)), atol=1e-4), "Verification failed"
