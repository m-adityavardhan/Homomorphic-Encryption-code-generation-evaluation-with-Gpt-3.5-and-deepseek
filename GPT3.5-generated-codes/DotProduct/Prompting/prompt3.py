
# Import necessary libraries
import tenseal as ts
import numpy as np

# Step 1: Generate encryption keys
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2 ** 40
public_key = context.public_key()
secret_key = context.secret_key()

# Step 2: Create encryptor and decryptor
encryptor = ts.Encryptor(context, public_key)
decryptor = ts.Decryptor(context, secret_key)

# Step 3: Define input vectors a and b
a = np.array([1.0, 2.0, 3.0, 4.0])
b = np.array([5.0, 6.0, 7.0, 8.0])

# Step 4: Encrypt input vectors
encrypted_a = encryptor.encrypt(ts.plain_tensor(a))
encrypted_b = encryptor.encrypt(ts.plain_tensor(b))

# Step 5: Compute dot product of encrypted vectors
encrypted_result = encrypted_a.dot(encrypted_b)

# Step 6: Decrypt result
result = decryptor.decrypt(encrypted_result)

# Step 7: Confirm decrypted output equals c = a.dot(b)
c = np.dot(a, b)
print("Decrypted result:", result)
print("Expected result:", c)
