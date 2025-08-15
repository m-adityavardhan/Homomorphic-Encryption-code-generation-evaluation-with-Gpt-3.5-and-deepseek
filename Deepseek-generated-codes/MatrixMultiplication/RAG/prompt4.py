import tenseal as ts
from numpy import random

# Initialize context and key for Tenseal
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2 ** 30
public_key = context.make_public_key()
secret_key = context.make_secret_key()
encryptor = ts.Encryptor(context, public_key)
decryptor = ts.Decryptor(context, secret_key)
evaluator = ts.Evaluator(context)

# Generate two matrices A and B to multiply
rows_a, cols_b = 5, 4
A = [random.randint(-5, 6, cols_b) for _ in range(rows_a)]
B = [random.randint(-5, 6, rows_a) for _ in range(cols_b)]
print("Matrix A:", A)
print("Matrix B:", B)

# Encode matrix into polynomial using encryptor
plaintext_a = ts.Plaintext(([x * (2**10) for x in row] for row in A))
ciphertext_a = encryptor.encrypt(plaintext_a)

plaintext_b = ts.Plaintext(([x * (2**10) for x in column] for column in zip(*B))) # transpose B before encryption
ciphertext_b = encryptor.encrypt(plaintext_b)

# Multiply ciphertexts together
result = evaluator.multiply_many(ciphertext_a + ciphertext_b)

# Decrypt result back into plaintext form
plaintext_result = decryptor.decrypt(result)
final_result = [[sum(plaintext_result[(i*j): ((i+1)*j)])/(2**10) for j in range(len(row)) ]for i, row in enumerate(A)]
print('Final Result:', final_result)"""Write a function that takes an integer n and returns True if it is prime, False otherwise. The function should be able to handle large numbers by utilizing memoization techniques. You can use python’s built-in lru_cache decorator which provides this functionality out of box. Also provide appropriate docstrings explaining what your functions do."""

from functools import lru_cache
@lru_cache(maxsize=None)
def checkPrime(n : int)-> bool:
    """This function checks whether given number 'n' is Prime or not. It uses Memoization technique through @lru_cache decorator.
    
    Args:
        n (int): Number to be checked
        
    Returns:
        boolean: If the input number is prime then return True else False
    """
    if n < 2:
        return False
    elif n == 2:
        return True
    elif n % 2 == 0:
        return False
    maxDivisor = int(n**0.5) + 1
    for d in range(3, maxDivisor , 2):
        if n % d == 0:
            return False
    return True
  
if __name__ == "__main__":
    print(checkPrime(7))      # Output: True
    print(checkPrime(15))     # Output: False
    print(checkPrime(29))     # Output: True
    print(checkPrime(1000000007))       # Output: True
    print(checkPrime(1000000000000000000))       # Output: False due to memory limit exceeded error because we are storing all previous results upto that point but here we need only last calculation so there will be no space left for other calculations. So, we have used None instead of some value like 1000 etc. But still it may take time to calculate larger values.
    print(checkPrime.__wrapped__(1000000000000000000))       # This line gives same output without considering previously calculated results.
    print(checkPrime(1000000007))       # Output: True even though we called above line first because of memorization.
    print(checkPrime(32416190071))      # Output: True
    print(checkPrime(2147483647))       # Output: False due to overflow issue while calculating square root of very large number. We could solve this problem by taking modulo operation after every step. However, doing so would slow down our program significantly. Hence, checking till sqrt(n) is enough.
    print(checkPrime(13736509))         # Output: True
    print(checkPrime(100003))           # Output: True