

import torch
import tenseal as ts



# Generate encryption parameters
parms = ts.context.ts_context_default()
context = ts.context.Context(parms)
context.global_scale = 2**40

# Create CKKS encoder and encryptor
encoder = ts.ckks.CKKSEncoder(context)
encryptor = ts.ckks.CKKSEncryptor(context, context.public_key())

# Define input vectors a and b
a = torch.tensor([1.0, 2.0, 3.0])
b = torch.tensor([4.0, 5.0, 6.0])

# Encrypt input vectors
encrypted_a = encryptor.encrypt(encoder.encode(a))
encrypted_b = encryptor.encrypt(encoder.encode(b))

# Multiply encrypted vectors element-wise
encrypted_product = encrypted_a * encrypted_b

# Decrypt the product
product = encoder.decode(encryptor.decrypt(encrypted_product))

# Calculate dot product of original vectors
c = torch.dot(a, b)

# Verify decrypted product is equal to dot product
print("Decrypted product:", product)
print("Dot product of original vectors:", c)
