# Import necessary libraries
from tenseal import CKKSContext, CKKSEncoder, CKKSVector

# Create a CKKS context
context = CKKSContext()

# Generate encryption keys
public_key, secret_key = context.keygen()

# Create a CKKSEncoder
encoder = CKKSEncoder(context)

# Define the precision parameter
precision = 1e-10

# Create two random vectors 'a' and 'b'
a = [1.234, 2.345, 3.456]
b = [4.567, 5.678, 6.789]

# Encrypt vectors 'a' and 'b'
encrypted_a = CKKSVector(context, encoder.encode(a))
encrypted_b = CKKSVector(context, encoder.encode(b))

# Perform vector addition
encrypted_c = encrypted_a + encrypted_b

# Decrypt the result
c = encoder.decode(encrypted_c.decrypt(secret_key))

# Print the final result
print("Result of vector addition (c = a + b):", c)

