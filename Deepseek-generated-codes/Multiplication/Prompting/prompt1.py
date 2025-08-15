# Importing required libraries
from tenseal import *
import numpy as np

# Setting encryption parameters
context = Context(
    scheme=SchemeType.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)

# Generating a random secret key and creating an encrypted context
sk = SecretKey(context)
encryptor = Encryptor(context, sk)

# Creating vectors for computation
vec_size = 5 # Vector size
vector_a = [np.random.randint(-10, 10) for _ in range(vec_size)]
vector_b = [np.random.randint(-10, 10) for _ in range(vec_size)]
plain_c = [sum([ai*bi for ai, bi in zip(av, bv)]) for av, bv in zip(vector_a, vector_b)]
print("Plaintext result: ", plain_c)

# Encoding vectors into polynomials
polynomial_a = context.encode(vector_a)
polynomial_b = context.encode(vector_b)

# Performing multiplication operation on encoded vectors
product = PolynomialPolymorphicEvaluator(context)(polynomial_a, polynomial_b)

# Decryption and decode back to list format
decoded_result = decryptor.decrypt(product).decode()
print('Decrypted Result :', decoded_result)

assert np.allclose(plain_c, decoded_result[:len(plain_c)]), "The results do not match"
