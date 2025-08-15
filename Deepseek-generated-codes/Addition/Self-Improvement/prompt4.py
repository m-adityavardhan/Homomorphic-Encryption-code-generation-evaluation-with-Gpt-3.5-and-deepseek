# Importing required libraries
from tenseal import *
import numpy as np

def create_ckks_context(poly_modulus_degree: int = 4096):
    # Creates a new context using the given polynomial modulus degree 
    return SEALContext(CKKSParameters(poly_modulus_degree))

def keygen(context):
    # Generates public-private keys pair
    kp = context.keygen()
    return kp.secret_key, kp.public_key

def encryption(plaintexts, public_key):
    # Encrypts plaintexts into encrypted vectors
    return [public_key.encrypt(pt) for pt in plaintexts]

def addition(ciphertext1, ciphertext2, context):
    # Adds two ciphertexts together
    result = Evaluator(context)(ciphertext1, ciphertext2, sum_type=SumType.INTEGER)
    return result

def decryption(result, secret_key):
    # Decrypts the result back into plaintext form
    return secret_key.decrypt(result)

if __name__ == "__main__":
    
    # Create a CKKS context
    context = create_ckks_context()
  
    # Key generation
    sk, pk = keygen(context)
      
    # Define three values 'a', 'b' and 'c' which are equal to their sums i.e., c = a + b
    a = np.random.randn(5)
    b = np.random.randn(5)
    c = a + b
        
    # Encryption
    e_a = encryption([x for x in a], pk)
    e_b = encryption([y for y in b], pk)
       
    # Operation - Addition
    e_c = addition(e_a[0], e_b[0], context)
     
    # Decryption
    d_c = decryption(e_c, sk)
          
    print("Decrypted value : ",d_c[:5])
    print("Original value : ",c)

def encryption(plaintexts, public_key):
    # Encrypts plaintexts into encrypted vectors
    return [public_key.encrypt(pt) for pt in plaintexts]

def addition(ciphertexts, context):
    assert len(set(len(ct) for ct in ciphertexts)) == 1, "All inputs must have same length!"
    result = ciphertexts[0].copy()
    evaluator = Evaluator(context)
    for ct in ciphertexts[1:]:
        evaluator(result, ct, result, SumType.INTEGER)
    return result

def decryption(result, secret_key):
    # Decrypts the result back into plaintext form
    return secret_key.decrypt