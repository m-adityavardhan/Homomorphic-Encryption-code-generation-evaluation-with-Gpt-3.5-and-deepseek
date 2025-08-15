
# Importing required libraries
from tenseal import *
import numpy as np

def add_ciphertexts(context):
    # Creates two vectors a = [10, 20] and b = [30, 40].
    a = context.encrypt(np.array([10, 20]))
    b = context.encrypt(np.array([30, 40]))
    
    # Adds these encrypted vectors together to get result c = a + b.
    c = a + b

    return c

if __name__ == "__main__":
    # Setup Tenseal Context
    context = SEALContext()
    print("Ciphertext after addition: ", add_ciphertexts(context))
