# Import necessary libraries
import tenseal as ts

# Define function for CKKS-based matrix multiplication
def matrix_multiplication(A, B, poly_modulus_degree, scale):
    # Create TenSEAL context with specified parameters
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree, scale)
    
    # Create encryption parameters
    context.global_scale = scale
    context.generate_galois_keys()
    
    # Encrypt matrices A and B
    enc_A = ts.ckks_vector(context, A)
    enc_B = ts.ckks_vector(context, B)
    
    # Perform matrix multiplication
    enc_C = enc_A.dot(enc_B)
    
    # Decrypt the result
    C = enc_C.decrypt()
    
    return C

# Example test case
A = [[1.0, 2.0], [3.0, 4.0]]
B = [[5.0, 6.0], [7.0, 8.0]]
poly_modulus_degree = 8192
scale = 2**40

# Perform matrix multiplication with specified parameters
C = matrix_multiplication(A, B, poly_modulus_degree, scale)

# Confirm decrypted product
print(C)
