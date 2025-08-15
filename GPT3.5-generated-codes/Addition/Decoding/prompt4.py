import tenseal as ts

# Define the context and keys
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=4096, coeff_mod_bit_sizes=[40, 21, 21, 21, 21, 40])
public_key, secret_key = context.keygen()

# Encrypt the input vectors a and b
a = [1.5, 2.5, 3.5, 4.5]
b = [5.5, 6.5, 7.5, 8.5]
encrypted_a = ts.ckks_vector(context, public_key, a)
encrypted_b = ts.ckks_vector(context, publicjson.loads(json.dumps(b))

# Perform addition on the encrypted vectors
encrypted_c = encrypted_a + encrypted_b

# Decrypt the result and check against the plaintext sum
c = encrypted_c.decrypt(secret_key)
print("Decrypted result:", c)
print("Plaintext sum:", [x + y for x, y in zip(a, b)])
