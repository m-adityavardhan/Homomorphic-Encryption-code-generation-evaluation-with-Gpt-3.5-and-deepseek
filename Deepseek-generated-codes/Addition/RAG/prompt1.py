
import tenseal as ts
import numpy as np

# Setup Tenseal context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
print("Global scale set to ", context.global_scale)

# Key generation
public_key = context.make_public_key()
secret_key = context.make_secret_key()
encryptor = ts.Encryptor(context, public_key)
evaluator = ts.Evaluator(context)
decryptor = ts.Decryptor(context, secret_key)

# Plaintext vectors
plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

# Vector encryption
enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

# Addition
result = evaluator.add(enc_vec1, enc_vec2)

# Decryption and check correctness
expected = [sum(x) for x in zip(plain_vec1, plain_vec2)] # Expected values are computed by adding corresponding elements from plain text vectors
decrypted_result = result.decrypt()
is_correct = np.array_equal(decrypted_result, expected)

if is_correct :
    print('The results match')
else:
    print('Something went wrong...')
    
print(f'Expected Result:{expected}, Obtained Result:{decrypted_result}')
