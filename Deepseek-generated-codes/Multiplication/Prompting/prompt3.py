# Importing required libraries for encryption/decryption with Tenseal
from tenseal import *
import numpy as np

def main():
    # Setting up context
    context = Context(
        scheme=SchemeType.CKKS, 
        poly_modulus_degree=8192,
        coeff_mod_bit_sizes=[60, 40, 40, 60]
    )
    
    # Generating keys
    public_key = context.generate_public_key()
    secret_key = context.secret_key
    encryptor = Encryptor(context, public_key)
    evaluator = Evaluator(context)
    decryptor = Decryptor(context, secret_key)
  
    # Creating vectors a and b
    vector_size = 5
    a = [np.random.randint(-10, 10) for _ in range(vector_size)]
    b = [np.random.randint(-10, 10) for _ in range(vector_size)]
      
    print("Vector A: ", a)
    print("Vector B: ", b)
        
    # Encoding vectors into plaintext polynomials
    plain_polyA = Plaintext(context, a)
    plain_polyB = Plaintext(context, b)
     
    # Encrypting the vectors
    encrypted_vecA = encryptor.encrypt(plain_polyA)
    encrypted_vecB = encryptor.encrypt(plain_polyB)
          
    # Multiplying the two encrypted vectors together
    result = evaluator.multiply_many(encrypted_vecA, encrypted_vecB)
         
    # Decrypting the resulting polynomial
    decrypted_result = decryptor.decrypt(result)
           
    # Calculate expected output by doing actual multiplication on raw data
    expected_output = [ai*bi for ai, bi in zip(a, b)]
            
    # Print results
    print("\nDecrypted Result :", decrypted_result)
    print("Expected Output :", expected_output)
                
if __name__ == "__main__":
    main()
