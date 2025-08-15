import numpy as np
# Generating two random 10x10 matrices with integer values between -50 to 50
np.random.seed(42) # For reproducibility
A = randint(-50, high=50, size=(10, 10))
B = randint(-50, high=50, size=(10, 10))
C = np.matmul(A, B)   # Compute expected result without encryption

context = ts.Context()    # Initialize Tenseal Context
poly_modulus_degree = 8192     # Set poly_modulus degree
coeff_modulus = [60] * 3 + [30] * 1 + [60]      # Coefficient modulus choice
context.set_context(ts.SCHEME_TYPE.BFV, poly_modulus_degree, coeff_modulus)

secret_key = context.create_secret_key()          # Create secret key
public_key = context.get_public_key()              # Get public key
encryptor = ts.Encryptor(context, public_key)       # Initialise Encryptor object
evaluator = ts.Evaluator(context)                   # Initialise Evaluator object
ciphertexts = []                                    # List to store ciphertexts

for mat in [A, B]:                                  # Loop through each matrix
    vect = mat.flatten().tolist()                  # Flattening into a list
    plaintext = ts.Plaintext(vect)                 # Convert it to Plaintext
    ciphertext = encryptor.encrypt(plaintext)      # Encryption
    ciphertexts.append(ciphertext)                 # Append to our list

result = evaluator.multiply_many(*ciphertexts[:-1])        # Homomorphic Matrix Multiplication
decrypted_result = ts.Decryptor(context, secret_key).decrypt(result)         # Decryption
final_matrix = np.array(decrypted_result.values()).reshape((10, 10)).round(2) # Reshaping back to original form after rounding off upto 2 decimal places
print("Result: \n", final_matrix)                         # Print Resultant Matrix
assert np.allclose(final_matrix, C), "Matrices are not equal!"           # Check if both matrices are close enough or not
