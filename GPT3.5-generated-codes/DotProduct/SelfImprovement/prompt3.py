# Import necessary libraries
import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Create encryption parameters
public_key, secret_key = context.keygen()
encryptor = ts.Encryptor(context, public_key)
decryptor = ts.Decryptor(context, secret_key)

# Define vectors a and b
a = [1.0, 2.0, 3.0, 4.0]
b = [5.0, 6.0, 7.0, 8.0]

# Encrypt vectors a and b
enc_a = encryptor.encrypt(ts.PlainText([a]))
enc_b = encryptor.encrypt(ts.PlainText([b]))

# Compute dot product of encrypted vectors
enc_dot_product = enc_a * enc_b

# Decrypt dot product
decrypted_dot_product = decryptor.decrypt_batch(enc_dot_product)

# Calculate result of a * b
result = sum(a[i] * b[i] for i in range(len(a)))

# Decrypt the result of a * b
enc_result = encryptor.encrypt(ts.PlainText([result]))
decrypted_result = decryptor.decrypt(enc_result)

# Check if a[i]*b[i] sums to c=a?b
print("Dot product of a and b:", decrypted_dot_product)
print("Result of a * b:", decrypted_result)
