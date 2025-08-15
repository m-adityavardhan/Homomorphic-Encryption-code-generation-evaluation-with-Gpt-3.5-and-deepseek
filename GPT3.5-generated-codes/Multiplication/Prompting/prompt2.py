# Import necessary libraries
import tenseal as ts
import numpy as np

# Step 1: Set up encryption parameters
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60,40,40,60])
context.global_scale = 2**40
context.generate_galois_keys()
# Step 2: Generate random vectors 'a' and 'b'
a = np.random.rand(5)
b = np.random.rand(5)

# Step 3: Encrypt the vectors 'a' and 'b'
enc_a = ts.ckks_vector(context, a)
enc_b = ts.ckks_vector(context, b)

# Step 4: Multiply the encrypted vectors
enc_result = enc_a * enc_b

# Step 5: Decrypt the result and verify correctness
dec_result = enc_result.decrypt()
plain_result = np.multiply(a, b)

# Check if the decrypted result matches the plaintext multiplication result
if np.allclose(dec_result, plain_result):
    print("Multiplication successful! Result matches plaintext multiplication.")
else:
    print("Multiplication failed! Result does not match plaintext multiplication.")
