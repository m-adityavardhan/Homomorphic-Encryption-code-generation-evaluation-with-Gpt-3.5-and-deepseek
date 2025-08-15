# Import necessary libraries
import tenseal as ts

# Generate encryption parameters
parms = ts.PlainText()

# Create a TenSEAL context with the generated parameters
context = ts.Context(parms)

# Generate public and secret keys
public_key, secret_key = context.keygen()

# Create CKKS encoder and encryptor
encoder = ts.CKKSEncoder(context)
encryptor = ts.Encryptor(context, public_key)

# Encode the input values a and b
a = 5.0
b = 3.0
encoded_a = encoder.encode(a)
encoded_b = encoder.encode(b)

# Encrypt the encoded values
encrypted_a = encryptor.encrypt(encoded_a)
encrypted_b = encryptor.encrypt(encoded_b)

# Perform the multiplication operation on the encrypted values
encrypted_c = encrypted_a * encrypted_b

# Decrypt the result
decryptor = ts.Decryptor(context, secret_key)
result = decryptor.decrypt(encrypted_c)

# Decode the decrypted result
decoded_result = encoder.decode(result)

# Confirm correctness by printing the result
print(f"The result of {a} * {b} is: {decoded_result}")
