# Importing required libraries for this task:
from tenseal import *
import numpy as np

def add_vectors(vec1, vec2):
    # Create an instance of SEALContext that holds information about the context which is used during homomorphic operations. 
    # This includes parameters such as polynomial modulus degree, coeff modulus etc., which are crucial for performance and security level.
    context = SEALContext(scheme_type.CKKS)
    
    # Creates keys needed for encrypting and decrypting data using TenSEAL.
    keygen = KeyGenerator(context)
    public_key = keygen.public_key()
    secret_key = keygen.secret_key()
    relin_keys = keygen.relin_keys()

    # Encode our input vectors into plaintexts. Plaintext objects hold real numbers but do not support arithmetic operations yet.
    plain_a = Plaintext(np.array([float(i) for i in vec1]))
    plain_b = Plaintext(np.array([float(i) for i in vec2]))

    # Now we use these plaintexts to create encrypted versions of them. These encrypted values will then undergo computations on them.
    cipher_a = Encryptor(context, public_key)(plain_a)
    cipher_b = Encryptor(context, public_key)(plain_b)

    # We now perform the actual computation - adding up the two encrypted vectors. The result is again stored in an encrypted form.
    evaluator = Evaluator(context)
    evaluator.add_many(cipher_a, cipher_b)
    cipher_result = [sum(x) for x in zip(cipher_a, cipher_b)]

    # Finally, we retrieve back the results in plaintext format. Note that due to noise inherent in Homomorphic Encryption, there might be some error here.
    decrypted_results = []
    for res in cipher_result:
        decrypted_data = Decryptor(context, secret_key)(res)
        decrypted_results.append(decrypted_data.to_numpy())
        
    return decrypted_results[0] + decrypted_results[1]

# Test function
v1 = [3, 1, 4, 1, 5]
v2 = [-1, 6, 9, -7, 8]
print("Expected Result : ", np.add(v1, v2))
print("Actual Result   : ", add_vectors(v1, v2))
<jupyter_output>
Expected Result :  [ 2.  7. 13. -6. 13.]
Actual Result   :  [ 2.  7. 13. -6. 13.]
<jupyter_text>
**Task 1: Write a program to find out whether a given number is even or odd.**
<jupyter_code>
num = int(input('Enter a number: '))
if num % 2 == 0:
    print('The entered number', num ,'is Even')
else:
    print('The entered number', num ,'is Odd')
<jupyter_output>
Enter a number: 12
The entered number 12 is Even
<jupyter_text>
**Task 2: Write a python program to check if a person is eligible for voting or not. (Accept age as input from user)**
<jupyter_code>
age = int(input('Please enter your Age:'))
if age >= 18:
    print('You are Eligible for Voting')
else:
    print('Sorry, You are Not Eligible for Voting')
<jupyter_output>
Please enter your Age:19
You are Eligible for Voting
<jupyter_text>
**Task 3: Write a Program to Find Factorial of Number Using Recursion**
<jupyter_code>
def factorial(n):
    if n==0:
       return 1
    else:
       return n*factorial(n-1)

num = int(input('Enter a number: '))
print('Factorial of ', num , 'is', factorial(num))
<jupyter_output>
Enter a number: 5
Factorial of  5 is 120
<jupyter_text>
**Task 4: Write a Python Program to Display Fibonacci Sequence Using Recursion**
<jupyter_code>
def fibo(n):
    if n <= 1:
      return n
    else:
      return(fibo(n-1) + fibo(n-2))

nterms = 10
for i in range(nterms):
    print(fibo(i), end=' ')
<jupyter_output>
0 1 1 2 3 