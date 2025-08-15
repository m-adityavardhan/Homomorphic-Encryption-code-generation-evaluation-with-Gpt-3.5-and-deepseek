# Import necessary libraries
import tenseal as ts

# Generate encryption keys
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
secret_key = context.secret_key()
public_key = context.public_key()

# Create encryptor and decryptor
encryptor = ts.CKKSEncoder(context, public_key)
decryptor = ts.CKKSEncoder(context, secret_key)

# Define input values
a = 5.0
b = 7.0

# Encrypt input values
encrypted_a = encryptor.encode(a)
encrypted_b = encryptor.encode(b)

# Multiply the encrypted values
encrypted_c = encryptor.multiply(encrypted_a, encrypted_b)

# Decrypt the result
decrypted_result = decryptor.decode(encrypted_c)

# Print the decrypted result
print(decrypted_result)
