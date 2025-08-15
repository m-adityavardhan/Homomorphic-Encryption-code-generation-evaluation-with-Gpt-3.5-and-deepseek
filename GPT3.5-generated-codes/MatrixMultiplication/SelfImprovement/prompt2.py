import torch
import tenseal as ts

def encrypted_matrix_multiplication(matrix1, matrix2):
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    
    plain1 = ts.plain_tensor(matrix1)
    plain2 = ts.plain_tensor(matrix2)
    
    enc1 = ts.encrypt(context, plain1)
    enc2 = ts.encrypt(context, plain2)
    
    result_encrypted = ts.matmul(enc1, enc2)
    
    result_plain = ts.decrypt(context, result_encrypted)
    
    return result_plain

# Create 10x10 matrices using torch
input_matrix1 = torch.randn(10, 10)
input_matrix2 = torch.randn(10, 10)

# Perform encrypted matrix multiplication
result_tensor = encrypted_matrix_multiplication(input_matrix1, input_matrix2)

# Compare the result with torch's matrix multiplication
assert torch.allclose(torch.matmul(input_matrix1, input_matrix2), result_tensor.to(tstype=torch.float))

print("Matrix multiplication successful!")
