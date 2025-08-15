# Importing required libraries for encryption/decryption using Tenseal library 
from tenseal import *
import numpy as np

def main():
    # Setting up context
    # Here we are setting up a SEALContext object which holds parameters defining the cryptographic scheme used by our program.
    # The most important parameter is the polynomial modulus degree, which determines the size of the vectors that can be encrypted.
    # Higher values will result in larger keys but also more computationally intensive operations.
    context = SEALContext(scheme_type.CKKS, poly_modulus_degree=8192)
    
    # Key Generation
    # We generate two public-private keypairs: one for encrypting data, another for relinearization.
    # This allows us to perform homomorphic computations on encrypted data without needing to decrypt it first.
    kgen = KeyGenerator(context)
    public_key = kgen.public_key()
    secret_key = kgen.secret_key()
    relin_keys = kgen.relin_keys()

    # Encoding vector 'a' and 'b'. In this case, they are random numbers generated between -5 and 5.
    # These numbers get encoded into plaintexts which then get encrypted into ciphertexts.
    encoder = BatchEncoder(context)
    a = [np.random.uniform(-5, 5) for _ in range(3)]  
    b = [np.random.uniform(-5, 5) for _ in range(3)]
    plain_a = encoder.encode(a)
    plain_b = encoder.encode(b)

    # Encryption
    # Now these plaintexts get encrypted into ciphertexts under the public key.
    evaluator = Evaluator(context)
    cipher_a = Encryptor(context).encrypt(plain_a)
    cipher_b = Encryptor(context).encrypt(plain_b)

    # Dot Product Computation
    # To compute the dot product, we multiply corresponding elements together and add them up.
    # For efficiency reasons, we use batch multiplication instead of regular ones.
    prod = evaluator.multiply_many(cipher_a, cipher_b)
    res = evaluator.sum(prod)

    # Decryption
    # Finally, we decrypt the resulting ciphertext back into a plaintext value.
    decryptor = Decryptor(context)
    final_result = decoder.decode(decryptor.decrypt(res))

    print("Decrypted Result : ",final_result )
if __name__ == "__main__":
	main()
# ```
# This script performs a simple example of computing the dot product of two vectors `a` and `b` using Convolutional Knapsack Secret Sharing (CKKS) method provided by Tenseal library. It generates random floating point number arrays for both `a` and `b`, encodes them, encrypts them, multiplies them elementwise, sums their results, and finally decrypts the result. Note that due to noise added during encryption and decryption process, exact match may not happen. But close enough should do. Also note that running above python scripts requires installing Tenseal package via pip install command i.e., pip install tenseal.
# Also remember that higher degrees might lead to longer execution times or even memory issues depending upon your system configuration. So choose wisely based on your requirements.
# The given solution assumes that lengths of lists 'a' and 'b' are same. If they aren't, additional error checking would need to be implemented.
# '''

# ```python
# # Importing required libraries for encryption/decryption using Tenseal library 
# from tenseal import *
# import numpy as np

# def main():
#     # Setting up context
#     # Here we are setting up a SEALContext object which holds parameters defining the cryptographic scheme used by our program.
#     # The most important parameter is the polynomial modulus degree, which determines the size of the vectors that can be encrypted.
#     # Higher values will result in larger keys but also more computationally intensive operations.
#     context = SEALContext(scheme_type.CKKS, poly_modulus_degree=4096)
    
#     # Key Generation
#     # We generate two public-private keypairs: one for encrypting data, another for relinearization.
#     # This allows us to perform homomorphic computations on encrypted data without needing to decrypt it first.
#     kgen = KeyGenerator(context)
#     public_key = kgen.public_key()
#     secret_key = kgen.secret_key()
#     relin_keys = kgen.relin_keys()

#     # Encoding vector 'a' and 'b'. In this case, they are random numbers generated between -5 and 5.
#     # These numbers get encoded into plaintexts which then get encrypted into ciphertexts.
#     encoder = BatchEncoder(context)
#     a = [-2.7, 3.4, 1.1]  
#     b = [1.2, 2.6, -0.8]
#     plain_a