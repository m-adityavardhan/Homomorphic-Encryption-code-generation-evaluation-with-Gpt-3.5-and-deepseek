# Importing required libraries
from tenseal import *
import numpy as np

# Setting up SEALContext and keys
context = SEALContext(scheme_type=SchemeType.bfv)  # BFV is a specific scheme that allows arithmetic operations on encrypted data
keygen = KeyGenerator(context)                    # Generating public/private key pairs
public_key = keygen.public_key()                  # Public key to encrypt data
secret_key = keygen.secret_key()                  # Secret key to decrypt data
encryptor = Encryptor(context, public_key)         # Creates an encryption tool with given context and public key
decryptor = Decryptor(context, secret_key)         # Creates a decryption tool with given context and private key
evaluator = Evaluator(context)                     # Creates an evaluator tool with given context

# Initializing plaintext vectors
plain_vec1 = [2]                                  # Plain text vector 'a'
plain_vec2 = [3]                                  # Plain text vector 'b'

# Converting plaintext vectors into polynomial representation
poly1 = PolyModulusTailManager.auto_level().build_polynomial(plain_vec1)  
poly2 = PolyModulusTailManager.auto_level().build_polynomial(plain_vec2)   

# Encoding these polynomials into CipherText objects
cipher_vec1 = encryptor.encrypt(poly1)            
cipher_vec2 = encryptor.encrypt(poly2)           

# Performing Homomorphic Addition Operation
evaluator.add_inplace(cipher_vec1, cipher_vec2)    

# Getting back the resultant polynomial by performing decryption operation
result_poly = decryptor.decrypt(cipher_vec1)      

print("The result after homomorphic addition: ", result_poly.coeffs())

# Importing required libraries
from tenseal import *
import numpy as np

# Increasing BitSize for better security level
BitSize = 4096                                     # Changed Bit Size

# Setting up SEALContext and keys
context = SEALContext(scheme_type=SchemeType.bfv, poly_modulus_degree=BitSize)     
keygen = KeyGenerator(context)                     
public_key = keygen.public_key()                  
secret_key = keygen.secret_key()                  
encryptor = Encryptor(context, public_key)         
decryptor = Decryptor(context, secret_key)          
evaluator = Evaluator(context)                      



