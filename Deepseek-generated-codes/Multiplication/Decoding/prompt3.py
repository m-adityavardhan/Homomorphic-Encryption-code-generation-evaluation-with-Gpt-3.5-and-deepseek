# Import required libraries
from tenseal import *
import numpy as np

def generate_variation(poly_modulus_degree: int = 2048, scale: float = None):
    # Initialize context with a specific poly_modulus degree and batch size 1
    ctx = Context(scheme=SchemeType.CKKS, poly_modulus_degree=poly_modulus_degree, coeff_mod_bit_sizes=[60, 35, 30, 30, 60])
    
    if not scale:
        scale = np.power(2.0, 30)   # Default scale factor for CKKS
        
    ctx.global_scale = scale

    # Generating random vectors 'a' & 'b' to perform operations on them
    a = [np.random.randint(-10, 10)]
    b = [np.random.randint(-10, 10)]

    # Encrypting vector 'a' & 'b' using Tenseal encryptor
    encrypted_a = Encryptor(ctx, public_key=PublicKey([i**2 for i in a]))
    encrypted_b = Evaluator(ctx).multiply_plain(encrypted_a, Plaintext(b))

    # Performing actual multiplication operation
    result = Evaluator(ctx).multiply(encrypted_a, encrypted_b)

    # Decryption of results back into plaintext
    dec_result = result.decrypt()

    return dec_result[-1]

print("Result after encryption/multiplication/decryption : ",generate_variation())
# ```
# This script will provide an example of performing basic arithmetic operations like addition, subtraction, etc., on two numbers which are encrypted using TenSEAL library in python. The function `generate_variation` takes parameters such as `poly_modulus_degree` and `scale` that can be adjusted according to your needs. It returns the last element of the resulting list which represents the final value after all computations have been performed. This demonstrates how we can use TenSEAL to carry out homomorphic computation over encrypted data.
