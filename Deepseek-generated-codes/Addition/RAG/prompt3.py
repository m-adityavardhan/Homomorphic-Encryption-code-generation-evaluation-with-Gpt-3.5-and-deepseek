import numpy as np
import tenseal as ts

def add_encrypted_vectors():
    # Setup Tenseal context
    # The parameters are chosen based on NTRU encryption standard
    # You can change these values according to your needs
    poly_modulus_degree = 8192
    coeff_mod_bit_sizes = [60, 40, 40, 60]
    
    # Create a SEALContext object which holds our security and performance parameters
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree, coeff_mod_bit_sizes)
    context.global_scale = 2**40
     
    # Generate Galois keys for rotations
    context.generate_galois_keys()
      
    # Initialize vectors
    plain_vec1 = [1.0, 2.0, 3.0, 4.0]
    plain_vec2 = [5.0, 6.0, 7.0, 8.0]
  
    # Encode vectors into polynomials
    enc_vec1 = ts.ckks_vector(context, plain_vec1)
    enc_vec2 = ts.ckks_vector(context, plain_vec2)
        
    # Perform vector addition
    result = enc_vec1 + enc_vec2
       
    # Decrypt results
    decrypted_result = result.decrypt()
         
    # Calculate expected value using python's builtin function
    expected = [sum(x) for x in zip(plain_vec1, plain_vec2)]
          
    # Check if decryption matches expectation
    is_close = np.allclose(decrypted_result, expected, rtol=1e-1)
           
    # Print out the result
    print("Decrypted Result :", decrypted_result)
    print('Is close ?', is_close)

if __name__ == "__main__":
    add_encrypted_vectors()

