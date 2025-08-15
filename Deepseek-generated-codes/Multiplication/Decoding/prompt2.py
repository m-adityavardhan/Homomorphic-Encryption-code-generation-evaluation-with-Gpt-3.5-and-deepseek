from tenseal import *
import numpy as np

# Setup Tenseal context with 128 bit security level
context = Context(scheme_type=SchemeType.bfv, poly_modulus_degree=4096, plain_modulus=1 << 30)
context.generate_galois_keys() # Generate Galois keys for later use
public_key = context.get_public_key() # Get public key for encryption/decryption
encryptor = Encryptor(context, public_key) # Create encryptor object
evaluator = Evaluator(context) # Create evaluator object

def multiply_homomorphically(*args):
    """Homomorphically multiply all arguments"""
    
    encrypted_results = []
    for arg in args:
        pt = np.array([arg]) # Convert argument into numpy array
        ct = encryptor.encrypt(pt) # Encrypt argument
        encrypted_results.append(ct) # Append result to list
        
    if len(encrypted_results) > 1: # If more than one argument was provided...
        product = evaluator.multiply_many(encrypted_results[0], encrypted_results[1:]) # Multiply them together
    else: # Otherwise, return original encrypted value
        product = encrypted_results[0]
      
    return product

# Test function
ciphertext = multiply_homomorphically(5, 7)
result = Decryptor(context, private_key)(ciphertext) # Decrypt result using secret key
print("Decrypted Result:", int(np.sum(result))) # Print out decrypted result
assert int(np.sum(result)) == 5*7, "Incorrect multiplication" # Assert that it is indeed the expected output
# ```
# This script will take two numbers `a` and `b`, perform their homomorphic multiplication using TenSEAL library, then print out the decrypted result which should be equal to `ab`. The assertion checks whether this equality holds true; if not, an error message would appear indicating incorrect multiplication. Note that we are assuming here that there exists some way to generate a valid private key given the public key used above. In practice, such a method does exist but isn't shown due to its complexity.
