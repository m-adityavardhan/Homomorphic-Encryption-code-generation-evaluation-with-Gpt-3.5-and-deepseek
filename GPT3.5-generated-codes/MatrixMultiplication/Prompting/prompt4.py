
# Import necessary libraries
from tenseal import CKKSContext, CKKSVector, Plaintext

# Define encryption parameters
parms = {
    'scheme': 'CKKS',
    'poly_modulus_degree': 4096,
    'coeff_mod_bit_sizes': [40, 21, 21, 21, 21, 21, 21, 21, 40]
}

# Create a CKKS context
context = CKKSContext(parms)
context.global_scale = 2 ** 40

# Define testcases A, B, C as 10x10 matrices
testcase_A = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
              [11, 12, 13, 14, 15, 16, 17, 18, 19, 20],
              [21, 22, 23, 24, 25, 26, 27, 28, 29, 30],
              [31, 32, 33, 34, 35, 36, 37, 38, 39, 40],
              [41, 42, 43, 44, 45, 46, 47, 48, 49, 50],
              [51, 52, 53, 54, 55, 56, 57, 58, 59, 60],
              [61, 62, 63, 64, 65, 66, 67, 68, 69, 70],
              [71, 72, 73, 74, 75, 76, 77, 78, 79, 80],
              [81, 82, 83, 84, 85, 86, 87, 88, 89, 90],
              [91, 92, 93, 94, 95, 96, 97, 98, 99, 100]]

testcase_B = [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
              [0, 1, 0, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 1, 0, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 1, 0, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 1, 0, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
              [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
              [0, 0, 0, 0, 0, 0, 0, 0, 0, 1]]

testcase_C = [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
              [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
              [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
              [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
              [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
              [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
              [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
              [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
              [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
              [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]

# Loop over testcases
for testcase in [testcase_A, testcase_B, testcase_C]:
    # Encode the testcase matrix into a plaintext tensor
    plain_matrix = Plaintext(context, testcase)
    
    # Multiply the encoded matrix by itself
    encrypted_matrix = context.encrypt(plain_matrix)
    result_matrix = context.multiply(encrypted_matrix, encrypted_matrix)
    
    # Decrypt the result matrix
    decrypted_result = result_matrix.decrypt()
    
    # Verify the result
    expected_result = [[sum([testcase[i][k] * testcase[k][j] for k in range(10)]) for j in range(10)] for i in range(10)]
    assert decrypted_result == expected_result
