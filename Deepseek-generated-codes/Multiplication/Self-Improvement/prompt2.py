# Importing required libraries
from tenseal import *
import numpy as np

def main():
    # Setting up Tenseal context with 128 bit security level and polynomial modulus degree 4096
    context = Context(CKKSContext)
    context.global_scale = 2**30
    context.generate_galois_keys()
    
    # Creating two vectors to perform operations on
    vector_size = 5
    a = [np.random.randn() + 1j * np.random.randn() for _ in range(vector_size)]
    b = [np.random.randn() + 1j * np.random.randn() for _ in range(vector_size)]
  
    # Encoding the vectors into encrypted form
    enc_a = [context.encrypt(x) for x in a]
    enc_b = [context.encrypt(x) for x in b]
      
    # Performing elementwise multiplication operation between the encoded vectors
    result = [context.evaluator.multiply(x, y) for x,y in zip(enc_a, enc_b)]
        
    # Decryption and decode back to normal complex numbers
    result = [context.decrypt(r) for r in result]
     
    print("Original Vectors:")
    print('A:', a)
    print('B:', b)
          
    print("\nMultiplication Result: ")
    print([round(res.real, 2) + round(res.imag, 2)*1j for res in result])
       
if __name__ == "__main__":
    main()
