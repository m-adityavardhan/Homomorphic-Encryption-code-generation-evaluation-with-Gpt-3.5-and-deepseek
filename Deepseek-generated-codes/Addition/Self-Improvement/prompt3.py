# Importing required libraries
from tenseal import *
import numpy as np

def add_vectors(vec1, vec2):
    # Create context object
    context = Context()
    
    # Generate Galois keys
    gal_keys = [context.keygen()]
    
    # Encrypt vectors
    enc_vec1 = list(map(lambda x: context.encrypt(x), vec1))
    enc_vec2 = list(map(lambda x: context.encrypt(x), vec2))
    
    # Add encrypted vectors
    result = list(map(lambda x, y: x + y, enc_vec1, enc_vec2))
    
    return result

if __name__ == "__main__":
    # Define two lists to be added
    vec1 = [3.0, 5.0, -7.0]
    vec2 = [-4.0, 8.0, 6.0]
  
    # Call function to perform addition
    res = add_vectors(vec1, vec2)
      
    print("Result after addition is : ",res)

from tenseal import *
import numpy as np

def add_vectors(vec1, vec2):
    # Normalizing Input Vectors
    norm_factor = 1 << 20
    scaled_vec1 = list(map(lambda x: int(x*norm_factor), vec1))
    scaled_vec2 = list(map(lambda x: int(x*norm_factor), vec2))
        
    # Creating context object
    context = Context()
     
    # Generating Galois Keys
    gal_keys = [context.keygen()]
       
    # Encrypting Scaled Vectors
    enc