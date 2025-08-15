# Importing required libraries
from tenseal import *
import numpy as np

# Setting up Tenseal context and keys
context = Context(ContextOptions(4096))  # Choosing a 4096 bit key
context.generate_galois_keys()          # Generating Galois Keys to perform Homomorphic Operations

# Creating SecretKey object
sk = SecretKey(context)                 # This is our secret key which will be used later on for decryption

# Encrypting vectors using TenSEAL's encrypt function
def encrypt_vector(vec):                # Function to encrypt vector 'vec'
    return [context.encrypt(x) for x in vec]  

# Decrypting encrypted vectors back into plaintext form
def decrypt_vector(encrypted_vec):      # Function to decrypt encrypted vector 'encrypted_vec'
    return [context.decrypt(x) for x in encrypted_vec]    

# Defining two random complex numbers
np.random.seed(123456789)             # Seeding so we get same values every time
complex_numbers = np.array([[1+2j, 2+3j], [3+4j, 4+3j]])       # Our input data

# Encrypting these complex numbers
encrypted_data = encrypt_vector(complex_numbers.flatten().tolist())       

# Performing elementwise multiplication between first row of encrypted data and second column of encrypted data
result = [context.evaluator.multiply(encrypted_data[i], encrypted_data[i + 2]) for i in range(len(encrypted_data[:-2]))]

# Adding some noise before decryption
noisy_result = result + np.random.normal(size=len(result)).tolist()

# Trying to retrieve original value by subtracting noisy_result from itself
original_value = [context.evaluator.sub(r, nr) for r,nr in zip(result, noisy_result)]

# Printing out results
print("Original Value: ", decrypt_vector(original_value)[0].real,"+",decrypt_vector(original_y)[0].imag,"j")
print("Noise Added: ", decrypt_vector(noisy_result)[0].real,"+",decrypt_vector(noisy_result)[1].imag,"j")
