# Importing required libraries
from tenseal import *
import numpy as np

# Setting up SEALContext
context = SEALContext(scheme_type.bfv)  # BFV is used here but can be other schemes like CKKS etc.
poly_modulus_degree = 4096           # The degree of the polynomial modulus
coeff_modulus = [60]                # Coefficient Modulus
context.set_context(poly_modulus_degree, coeff_modulus)

# Creating SecretKey, PublicKey & Encryptor objects
sk = context.secret_key()            # Secret key object
pk = context.public_key()             # Public key object
encryptor = Encryptor(context, pk)    # Encryption object

# Defining vectors a and b
vector_size = 1024                   # Size of vector
a = np.random.randint(-50, 50, size=vector_size)   # Vector 'a' filled with random integers between -50 and 50
b = np.random.randint(-50, 50, size=vector_size)   # Vector 'b' filled with random integers between -50 and 50

# Converting Numpy Arrays into Tenseal Plaintexts
plain_a = Plaintext(np.array([list(x) for x in a]))     # Convert array 'a' into plain text
plain_b = Plaintext(np.array([list(x) for x in b]))     # Convert array 'b' into plain text

# Encoding and encrypting the vectors
cipher_a = encryptor.encrypt(plain_a)                  # Encrypt 'a'
cipher_b = encryptor.encrypt(plain_b)                  # Encrypt 'b'

# Compute Dot Product using Evaluator
evaluator = Evaluator(context)                         # Create an evaluator object
dot_product = evaluator.multiply_many(cipher_a, cipher_b)      # Multiply encrypted vectors
summed = reducer.sum(dot_product)                      # Sum all elements after multiplication
decrypted = sk.decrypt(summed)                          # Decrypt the resulting ciphertext

# Comparing it with actual dot product computation
actual_result = np.dot(a, b)                            # Calculate dot product manually
print("Decrypted Result: ", list(decrypted))              # Print decrypted result
print("Actual Result: ", actual_result)                    # Print manual computed result
assert abs(actual_result - decrypted[0]) < 1e-3          # Assert if both results are close enough
# ```
# This script first sets up a `SEALContext` which defines the cryptographic parameters that will be used by the library. Then we define our secret key, public key and encryption scheme. We also create two integer vectors 'a' and 'b'. These are then converted into Tenseal Plaintexts and encrypted. After this, we use the Tenseal Evaluator class to compute their dot product. Finally, we decrypt the result and compare it against the expected value calculated manually. If they match within some tolerance level, the test passes; otherwise, it fails.
