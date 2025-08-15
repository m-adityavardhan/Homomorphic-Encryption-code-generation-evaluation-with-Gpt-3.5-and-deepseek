# Import necessary libraries
import tenseal as ts

# Load a and b from testcases
a = [1.5, 2.3, 3.1]
b = [4.2, 5.4, 6.6]

# Create TenSEAL context with custom scale and polynomial modulus
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Create CKKS encoder and encrypt a and b
encoder = ts.encoder.CKKSEncoder(context)
encryptor = ts.encryptor.CKKSEncryptor(context.public_key())
enc_a = encoder.encode(a)
enc_b = encoder.encode(b)
enc_a = encryptor.encrypt(enc_a)
enc_b = encryptor.encrypt(enc_b)

# Add encrypted a and b
enc_c = enc_a + enc_b

# Decrypt and decode result
decryptor = ts.decryptor.CKKSDecryptor(context.secret_key())
dec_c = decryptor.decrypt(enc_c)
result = encoder.decode(dec_c)

# Confirm correctness vs. c = a + b
c = [x + y for x, y in zip(a, b)]
print("Result:", result)
print("Expected:", c)
