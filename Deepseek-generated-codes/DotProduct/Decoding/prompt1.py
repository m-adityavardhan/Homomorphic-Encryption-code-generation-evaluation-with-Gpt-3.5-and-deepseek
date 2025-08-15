from tenseal import *
import numpy as np

def generate_snippets(n):
    # Initialize context and keys
    context = Context()
    kp = KeyPair().generate()
    
    # Generating random vectors
    vec1 = [np.random.randint(-50, 50) for _ in range(n)]
    vec2 = [np.random.randint(-50, 50) for _ in range(n)]
        
    # Encrypting vectors
    enc_vec1 = list(map(lambda x: int(x), vec1))
    enc_vec2 = list(map(lambda x: int(x), vec2))
      
    # Dot Product calculation using Tenseal's builtin function
    result = dot_product(enc_vec1, enc_vec2)
  
    print("Dot Product Result : ",result)

# Call Function
generate_snippets(3)
