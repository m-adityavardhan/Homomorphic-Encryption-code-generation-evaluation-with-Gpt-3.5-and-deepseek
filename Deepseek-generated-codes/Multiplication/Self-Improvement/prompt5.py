# Importing required libraries 
from tenseal import *
import numpy as np

def ckks_mult(poly1, poly2):
    # Creating a SEALContext object which holds all parameters related to the encryption scheme and keys
    context = SEALContext(CKKSParameters())
    
    # Key Generation
    keygen = KeyGenerator(context)
    public_key = keygen.public_key()
    secret_key = keygen.secret_key()
    relin_keys = keygen.relin_keys()

    encryptor = Encryptor(context, public_key)
    evaluator = Evaluator(context)
    decryptor = Decryptor(context)

    # Create plaintext objects holding vectors a & b
    pt_a = Plaintext(np.array([poly1]))
    pt_b = Plaintext(np.array([poly2]))

    # Encryption
    ct_a = encryptor.encrypt(pt_a)
    ct_b = encryptor.encrypt(pt_b)

    # Multiplication
    ct_mul = evaluator.multiply_plain(ct_a, pt_b)
    evaluator.relinearize_inplace(ct_mul, relin_keys)
    evaluator.rescale_to_next_inplace(ct_mul)

    # Decryption
    result = decryptor.decrypt(ct_mul)

    return result[0]
# ```
# This function takes two polynomials `poly1` and `poly2` as inputs and returns their product using Homomorphic Encryption with Tenseal library in python. The first step is creating a SEALContext that contains information about the cryptographic parameters used by the library. After this we generate our keys: one public-key for encryption, one private-key for decryption, and relinearization keys needed during homomorphic operations. We then create plaintext objects containing our input data and perform encryption on them. Finally, we multiply these encrypted values together, relinearize the result, rescale it back down to normal size, and finally decrypt the resulting value. This gives us the product of our original unencrypted numbers.

# The main issue here would be if the lengths of the arrays do not match up between polynomial 'a' and 'b'. In such cases, we need to pad shorter array with zeros until they are equal length before performing the operation. Also, ensure that the scales of the encoded messages are compatible i.e., same number of total coefficients. If not adjust the encoding parameters accordingly.

# Here is how you can modify the above script to handle different sized lists:

# ```python
def ckks_mult(poly1, poly2):
  
    maxlen=max(len(poly1), len(poly2))
	
	# Pad smaller list with zeroes
    while len(poly1)<maxlen:
        poly1.append(0)
        
    while len(poly2)<maxlen:
        poly2.append(0)
		
	# Continue with previous steps...
# ```
# In addition, when dealing with large datasets, consider increasing the depth parameter in the CKKSParameters constructor to increase precision. However, keep in mind that higher depths will also require more memory resources.

# Lastly, always remember to use error handling mechanisms where appropriate - especially around sensitive data processing tasks. For example, checking whether the provided arguments are indeed iterable etc.
