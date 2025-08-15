# Importing required libraries
from tenseal import *
import numpy as np

def vector_dot(vec1, vec2):
    # Create an encryption context object encryptor that will be used to 
    # generate keys during homomorphic computations
    ctx = Context(scheme=SchemeType.CKKS, poly_modulus_degree=8192)
    
    # Generate public/private key pair
    sk = SecretKey(ctx)
    pk = sk.relin_keys()

    # Encode vectors into plaintext polynomials
    pol_a = [ctx.encode(x) for x in vec1]
    pol_b = [ctx.encode(x) for x in vec2]

    # Encrypt the encoded vectors using the generated secret key
    ct_a = [encrypt(pk, x) for x in pol_a]
    ct_b = [encrypt(pk, x) for x in pol_b]

    # Compute the dot product of encrypted vectors
    result = [multiply(x, y) for x,y in zip(ct_a, ct_b)]
    result = sum(result)

    # Decryption and decoding of results
    res_dec = decrypt(sk, result)
    return ctx.decode(res_dec)

# Test vectors
vector_a = [3, -5, 7, 4]
vector_b = [-6, 8, 0, 2]
print("Dot Product: ", vector_dot(vector_a, vector_b))

