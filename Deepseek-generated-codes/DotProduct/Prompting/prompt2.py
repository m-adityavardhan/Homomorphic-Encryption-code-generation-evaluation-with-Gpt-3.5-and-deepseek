# Importing required libraries
from tenseal import *
import numpy as np

# Setting up SEALContext with default parameters
context = SEALContext(scheme_type.CKKS)  # defining encryption scheme type
poly_modulus_degree = 8192             # defining polynomial modulus degree
coeff_mod_bit_sizes = [60, 40, 40, 60]   # defining coefficient modulus bit sizes
context.set_context(poly_modulus_degree, coeff_mod_bit_sizes)    # setting context

# Creating SecretKey object from key generator
sk = context.keygen()    

# Encrypting vectors 'a' & 'b', creating encrypted vector objects ea & eb respectively
np.random.seed(123456789)       # seed random number generator
pt_a = np.random.randn(1 << 10)  # generating plaintext array 'a'
pt_b = np.random.randn(1 << 10)  # generating plaintext array 'b'
ea = encrypt_array(context, sk, pt_a)      # encrypting 'a' into 'ea'
eb = encrypt_array(context, sk, pt_b)      # encrypting 'b' into 'eb'
ec = ea*eb                                  # computing element-wise multiplication on encrypted data

# Decryption and computation of dot product
ct_c = sum([x.decrypt()[0]**2 for x in ec])        # squaring each item then summing them together
print("Decrypted result: ", ct_c)                   # printing out decrypted value
assert abs((sum(pt_a*pt_b)-ct_c)) < 1e-10           # asserting that difference between original and computed values are close enough
