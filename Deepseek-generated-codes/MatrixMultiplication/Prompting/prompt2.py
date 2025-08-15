
# Importing required libraries
from tenseal import *
import numpy as np

# Setting up SEALContext
context = SEALContext(scheme_type.bfv)
poly_modulus_degree = 4096
coeff_modulus = [60]*27 + [50]*38 + [50]*38 + [60]*27 # Coefficients modulo which to encode data
context.set_context(poly_modulus_degree, coeff_modulus)

# Creating SecretKey, PublicKey & Encryptor objects
sk = context.secret_key()
pk = context.public_key()
encryptor = Encryptor(context, pk)

# Generating random vectors A and B
np.random.seed(0)
vector_a = np.array([np.random.randint(-10, 10) for _ in range(10)]).reshape((10,))
vector_b = np.array([np.random.randint(-10, 10) for _ in range(10)]).reshape((10,))

# Converting vector into Tensor object
tensor_a = Tensor(vector_a, [10])
tensor_b = Tensor(vector_b, [10])

# Performing Homomorphic Matrix Multiplication using TenSEAL
ciphertext_a = encryptor.encrypt(tensor_a)
ciphertext_b = encryptor.encrypt(tensor_b)
result = ciphertext_a @ ciphertext_b

# Decryption and getting resultant plaintext tensor
decryptor = Decryptor(context, sk)
plaintext_result = decryptor.decrypt(result)
print("Decrypted Result:\n", plaintext_result.tolist())

# Comparing with actual dot product computation
dot_product = np.dot(vector_a, vector_b)
