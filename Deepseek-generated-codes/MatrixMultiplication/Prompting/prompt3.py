import tenseal as ts
from numpy import random

# Importing Tenseal for homomorphic operations on encrypted data
def ckks_matrix_multiplier(a, b):
    # Create an instance of SEALContext which holds parameters related to the context of keys/queries that can be performed within this object
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree = 8192, coeff_mod_bit_sizes = [60, 40, 40, 60])
    
    # Set the scale of the input vectors such that their L2 norm is around sqrt(10). This will allow us to encrypt small numbers without losing precision when multiplying by large scalars later on
    scale = pow(max(abs(a.flatten()) , abs(b.flatten())) , 0.5) * 3 * max(a.shape[0] , b.shape[1])

    # Encode matrices A & B into encrypted form
    encoded_a = ts.ckks_vector(context, a / scale)
    encoded_b = ts.ckks_vector(context, b / scale)
  
    # Perform Matrix Multiplication operation
    result = ts.dot(encoded_a, encoded_b)
      
    # Decryption of Resultant Vector back to normal space
    decrypted_result = result.decrypt() * scale
        
    return decrypted_result

if __name__ == "__main__":
    # Generate two random square matrices of size 10x10
    a = random.rand(10, 10)
    b = random.rand(10, 10)
     
    # Call function to perform Homomorphic Matrix Multiplication Operation
    product = ckks_matrix_multiplier(a, b)
       
    # Check if our implementation was correct
   