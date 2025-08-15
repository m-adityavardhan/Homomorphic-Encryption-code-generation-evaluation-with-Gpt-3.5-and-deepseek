import tenseal as ts
from random import randint

# Initialize context
context = ts.Context(ts.SCHEME_TYPE.CKKS)

def create_matrix():
    matrix=[]
    for i in range(10):
        row=[randint(-5,5) for _ in range(10)] # Randomly generate numbers between -5 & 5
        matrix.append(row)
    return matrix
    
print("Creating Matrices...")
matrice_a = create_matrix()
matrice_b = create_matrix()

# Set scale
scale = 2**30  
context.set_context_params(ts.SCHEME_TYPE.CKKS, poly_modulus_degree= 8192, coeff_mod_bit_sizes= [60, 40, 40, 60])
context.global_scale = scale

# Create Tensor objects from numpy arrays
seal_ciphertext_a = ts.ckks_vector(context, matrice_a)
seal_ciphertext_b = ts.ckks_vector(context, matrice_b)

# Multiplying two ckks vectors
result = seal_ciphertext_a * seal_ciphertext_b

# Decrypt result
decrypted_result = ts.decrypt(result)

# Print first few elements of decryption results
for i in range(5):
    print('Decrypted Result:', decrypted_result[:5], '\n')
    