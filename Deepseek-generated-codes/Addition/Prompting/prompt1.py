# Importing required libraries
from tenseal import *
import numpy as np

def main():
    # Initializing context for Tenseal
    context = Context(
        scheme_type=SchemeType.CKKS,
        poly_modulus_degree=8192,
        coeff_mod_bit_sizes=[60, 40, 40, 60]
    )
    
    # Generating keys
    context.generate_galois_keys()
    context.global_scale = 2**40
    
    # Creating an instance of SEALContext
    seal_context = context.seal_context()
    
    # Converting python lists 'a' & 'b' into tensors
    vector_a = [np.array([i]) for i in range(5)]
    vector_b = [np.array([i*2]) for i in range(5)]
  
    # Encryption of plaintext vectors
    enc_vector_a = [Ciphertext(seal_context) for _ in range(len(vector_a))]
    enc_vector_b = [Ciphertext(seal_context) for _ in range(len(vector_b))]
      
    for i in range(len(enc_vector_a)):
      enc_vector_a[i].pack(vector_a[i])
        
    for j in range(len(enc_vector_b)):
      enc_vector_b[j].pack(vector_b[j])
          
    # Addition of encrypted vectors
    sum_vectors = [Ciphertext(seal_context) for _ in range(len(enc_vector_a))]
    for k in range(len(sum_vectors)):
      sum_vectors[k] += enc_vector_a[k] + enc_vector_b[k]
            
    # Decryption of results
    decrypted_result = [sum_vectors[l].decrypt() for l in range(len(sum_vectors))]
              
    print("Decrypted Results : ", decrypted_result)
           
if __name__ == "__main__":
    main()
