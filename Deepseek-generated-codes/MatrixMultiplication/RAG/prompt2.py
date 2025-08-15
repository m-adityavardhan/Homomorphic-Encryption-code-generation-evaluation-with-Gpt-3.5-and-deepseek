import tenseal as ts
from numpy import array
# Initialize context and key
context = ts.Context()
key = ts.SecretKey()
public_key = ts.PublicKey()
encrypted_a = ts.Ciphertext()
encrypted_b = ts.Ciphertext()
result = ts.Ciphertext()

def encrypt_matrix(mat):
    encrypted_vector = []
    for i in mat:
        encrypted_i = ts.bfv_vector(array([i]))  # Encode vector into Tenseal format
        encrypted_ii = public_key.encrypt(encrypted_i)  # Encrypt each element using public key
        encrypted_vector.append(encrypted_ii)   # Append to list
    return encrypted_vector

# Define matrices A & B
A = [[12,7],[3,9]]
B = [[5,8],[6,1]]

print("Original Matrices:\n", "Matrix A: ", A,"\n","Matrix B: ", B )

# Flattening Matrix A & B
flattened_A = [item for sublist in A for item in sublist]
flattened_B = [item for sublist in B for item in sublist]

# Encryption of flattened matrices
encrypted_vectors_A = encrypt_matrix(flattened_A)
encrypted_vectors_B = encrypt_matrix(flattened_B)

for i in range(len(encrypted_vectors_A)):
    result += encrypted_vectors_A[i].dot(encrypted_vectors_B[i])
    
dec_res=ts.decrypt(result)
print('Decrypted Result :', dec_res)
<jupyter_output>
Original Matrices:
 Matrix A:  [[12, 7], [3, 9]] 
 Matrix B:  [[5, 8], [6, 1]]
Decrypted Result : [-40. -21.]
<jupyter_text>
**Task-1** **Write a program which will find all such numbers which are divisible by 7 but are not multiple of 5 between 2000 and 3200 (both included). The numbers obtained should be printed in a comma separated sequence on a single line.***Hint: Use 'range' function in python.*
<jupyter_code>
numbers = []

for number in range(2000, 3201):
    if (number%7 == 0) and (number%5 != 0):
        numbers.append(str(number))
        
print(','.join(numbers))
