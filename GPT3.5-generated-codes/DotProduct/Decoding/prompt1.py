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
enc_a = encryptor.encrypt(ts.PlainTensorFloat(context, a))
enc_b = encryptor.encrypt(ts.PlainTensorFloat(context, b))

# Perform dot product
enc_c = enc_a.dot(enc_b)

# Decrypt the result
c = decryptor.decrypt(enc_c)

# Verify correctness after summation
print(c)
