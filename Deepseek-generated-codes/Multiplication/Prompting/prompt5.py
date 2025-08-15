# Importing required libraries and modules
from tenseal import *
import torch  # For generating random numbers

def main():
    # Setting up Tenseal context
    context = Context(CKKS)
    context.global_scale = 2 ** 30
    context.generate_galois_keys()
    
    # Generating two vectors 'a' & 'b' using Pytorch tensors
    a = torch.randn([16])  
    b = torch.randn([16])
        
    # Encrypting these vectors to get encrypted vectors 'enc_a' & 'enc_b'
    enc_a = [context.encrypt(x) for x in a]
    enc_b = [context.encrypt(y) for y in b]
      
    # Multiplying corresponding elements of 'enc_a' & 'enc_b', getting resultant vector 'c'.
    c = [context.evaluator.multiply(x, y) for x, y in zip(enc_a, enc_b)]
     
    # Decryption of 'c' back to plaintext form
    dec_c = [context.decrypt(z) for z in c]
       
    print("Original values: ", a.tolist())
    print("\nDecrypted Values after Multiplication :", dec_c )
          
if __name__ == "__main__":
    main()
