# Import necessary libraries
import torch
import tenseal as ts

# Define the dimensions of the matrices
n = 10

# Generate the plaintext matrices A and B using torch
A = torch.randn(n, n)
B = torch.randn(n, n)

# Create a TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Create a CKKS encoder
encoder = ts.encoder.CKKSEncoder(context)

# Encrypt the plaintext matrices A and B
enc_A = ts.ckks_vector(encoder, A.flatten())
enc_B = ts.ckks_vector(encoder, B.flatten())

# Encrypt the matrices A and B
enc_A.encrypt()
enc_B.encrypt()

# Perform matrix multiplication using the encrypted matrices
enc_C = enc_A.dot(enc_B)

# Decrypt the result
dec_C = enc_C.decrypt()

# Reshape the decrypted result to a 10x10 matrix
C = dec_C.reshape(n, n)

# Compare the result with the original matrix multiplication result
torch_C = torch.matmul(A, B)
error = torch.norm(C - torch_C)

# Print the error
print("Error: ", error)
