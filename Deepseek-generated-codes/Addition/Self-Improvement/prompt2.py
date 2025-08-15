
import tenseal as ts
from random import randint

# Create two vectors and initialize them to some values
vec1 = [randint(0, 256) for _ in range(8)]
vec2 = [randint(0, 256) for _ in range(8)]

# Setup Tenseal context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=4096, coeff_mod_bit_sizes=[60])
context.global_scale = 2 ** 30
encryptor = ts.Encryptor(context)
evaluator = ts.Evaluator(context)
decryptor = ts.Decryptor(context)

# Encode vectors into encrypted form
ciphertext1 = encryptor.encrypt(vec1)
ciphertext2 = encryptor.encrypt(vec2)

# Adding encrypted vectors using evaluator's add method
result = evaluator.add(ciphertext1, ciphertext2)

# Decryption and decoding result back to regular python list format
plaintext = decryptor.decrypt(result)
print("Original Vectors:", vec1, vec2)
print("Sum Vector: ", plaintext[:len(vec1)]) # only print first len(vec1) elements because we added two same length lists

assert len(vec1) == len(vec2) == len(plaintext), "Vectors lengths do not match after addition operation"
for i in range(len(vec1)):
    assert vec1[i] + vec2[i] == plaintext[i], f"Error on element {i}: expected {vec1[i] + vec2[i]} but got {plaintext[i]}"
    
print("\nThe program has run successfully without throwing an assertion error.")
