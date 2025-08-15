# Importing required libraries
from tenseal import *
import numpy as np

# Setting up SEAL context using CKKS scheme
context = Context(CKKSContext())  # Using CKKS encryption scheme
context.global_scale = 2**30     # Scaling factor used by Tenseal internally during computations

# Creating an instance of Evaluator
evaluator = Evaluator(context)  

# Generating random vectors 'a' & 'b'
np.random.seed(123456789)       # Seeding RNG for reproducibility
a = np.random.randn(10).tolist()    # Random complex numbers list
b = np.random.randn(10).tolist()    # Another set of random complex numbers
print("Original Vectors:")
print('a', a)
print('b', b)

# Encrypting vectors 'a' & 'b'
enc_a = [context.ckks_vector(val) for val in a]      # List comprehension encrypts each element individually
enc_b = [context.ckks_vector(val) for val in b]

# Multiplying encrypted vectors 'a' & 'b'
product = evaluator.multiply_many(enc_a, enc_b)        # Multiplies corresponding elements from both lists together

# Decryption and comparison
dec_prod = [x.decrypt() for x in product]              # Decrypts back into plaintext values
c = [a[i]*b[i] for i in range(len(a))]                # Calculates expected result without encryption/decryption
print("\nDecrypted Product:", dec_prod)
print("Expected Result :", c)
assert np.allclose(dec_prod, c), "Mismatch between computed value and decrypted value"
