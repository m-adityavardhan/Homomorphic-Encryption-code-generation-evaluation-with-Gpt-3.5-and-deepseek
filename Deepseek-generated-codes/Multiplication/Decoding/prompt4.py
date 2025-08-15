# Importing required libraries 
from tenseal import *
import numpy as np
np.random.seed(123456789) # For reproducibility

def generate_vectors():
    a = [x for x in range(0, 10)]   # Vector A
    b = [y**2 for y in range(0, 10)] # Vector B
    
    return a, b

def main():
    context = Context()         # Create TensealContext
    context.global_scale = 2 ** 20      # Set global scale to 2^20
    context.generate_galois_keys()       # Generate Galois keys

    a, b = generate_vectors()        # Generate vectors

    print("Vector A: ", a)           # Print original vectors
    print("Vector B: ", b)

    # Encrypt vectors and perform multiplications
    encryptedA = list(map(lambda x : context.encrypt(x), a))
    encryptedB = list(map(lambda x : context.encrypt(x), b))

    results = []                     # Store all results here
    for i in range(len(encryptedA)):
        result = encryptedA[i] + encryptedB[i]          # Perform addition operation on corresponding elements
        results.append(result)                          # Append result into our array

    decrResults = list(map(lambda x : x.decrypt(), results))            # Decryption of results

    print("\nDecrypted Results:\n",decrResults )                       # Display decrypted results

if __name__ == "__main__":
    main()
