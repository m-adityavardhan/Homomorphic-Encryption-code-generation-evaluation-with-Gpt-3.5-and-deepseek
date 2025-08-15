# Import necessary libraries
import numpy as np
import tenseal as ts

# Define function for CKKS matrix multiplication with given multiplicative depth
def ckks_matrix_multiplication(A, B, depth):
    # Create TenSEAL context
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    context.global_scale = 2 ** 40
    context.generate_galois_keys()
    
    # Encrypt matrices A and B
    A_encrypted = ts.ckks_vector(context, A.flatten().tolist(), scale=2 ** 20)
    B_encrypted = ts.ckks_vector(context, B.flatten().tolist(), scale=2 ** 20)
    
    # Perform matrix multiplication
    C_encrypted = A_encrypted.dot(B_encrypted, depth=depth)
    
    # Decrypt result matrix C
    C = np.array(C_encrypted.decrypt())
    C = C.reshape((A.shape[0], B.shape[1]))
    
    return C

# Example test case
A = np.random.rand(2, 3)
B = np.random.rand(3, 2)
C = np.dot(A, B)

# Call the function with multiplicative depth of 3
result = ckks_matrix_multiplication(A, B, depth=3)

# Verify correctness by comparing with numpy result C
print("Result matches numpy dot product: ", np.allclose(result, C, atol=1e-3))
