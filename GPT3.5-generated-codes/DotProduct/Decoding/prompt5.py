# Import necessary libraries
import tenseal as ts

# Create a TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Generate keys
public_key, secret_key = context.keygen()

# Create encryption parameters
encoder = ts.encoder(context)
encryptor = ts.encryptor(context, public_key)

# Define the multiplicative depth
depth = 3

# Encrypt vectors a and b
a = [1.0, 2.0, 3.0, 4.0]
b = [2.0, 3.0, 4.0, 5.0]
encrypted_a = encryptor.encrypt(encoder.encode(a), depth=depth)
encrypted_b = encryptor.encrypt(encoder.encode(b), depth=depth)

# Compute dot product
encrypted_result = encrypted_a.dot(encrypted_b)

# Decrypt result
decryptor = ts.decryptor(context, secret_key)
result = decryptor.decrypt(encrypted_result)

# Decode and print result
result_plain = encoder.decode(result)
print(result_plain)

# Confirm c=a?b
c = sum([a[i]*b[i] for i in range(len(a))])
print(c)
