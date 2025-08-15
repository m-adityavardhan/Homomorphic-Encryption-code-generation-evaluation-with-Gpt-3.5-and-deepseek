# Import necessary libraries
from tenseal import ckks

# Generate encryption parameters
parms = ckks.CKKSEncoder().parms()

# Create a CKKS context
context = ckks.context.Context(parms)

# Generate keys
public_key, secret_key = ckks.keygen(context)

# Encrypt inputs a and b
a = [1.0, 2.0, 3.0, 0.0, 0.0, 0.0, 0.0, 0.0]
b = [4.0, 5.0, 6.0, 0.0, 0.0, 0.0, 0.0, 0.0]

encrypted_a = ckks.Ciphertext(context, public_key)
encrypted_b = ckks.Ciphertext(context, public_key)

ckks.encoder.encode(a, context, encrypted_a)
ckks.encoder.encode(b, context, encrypted_b)

# Perform addition
encrypted_result = ckks.Ciphertext(context, public_key)
ckks.evaluator.add(encrypted_a, encrypted_b, encrypted_result)

# Decrypt the result
result = ckks.encoder.decode(encrypted_result)

# # Verify correctness
# assert result == [5.0, 7.0, 9.0, 0.0, 0.0, 0.0, 0.0, 0.0]

# # Return the final snippet
# """
# Import necessary libraries
# from tenseal import ckks

# Generate encryption parameters
# parms = ckks.CKKSEncoder().parms()

# # Create a CKKS context
# context = ckks.context.Context(parms)

# # Generate keys
# public_key, secret_key = ckks.keygen(context)

# # Encrypt inputs a and b
# a = [1.0, 2.0, 3.0, 0.0, 0.0, 0.0, 0.0, 0.0]
# b = [4.0, 5.0, 6.0, 0.0, 0.0, 0.0, 0.0, 0.0]

# encrypted_a = ckks.Ciphertext(context, public_key)
# encrypted_b = ckks.Ciphertext(context, public_key)

# ckks.encoder.encode(a, context, encrypted_a)
# ckks.encoder.encode(b, context, encrypted_b)

# # Perform addition
# encrypted_result = ckks.Ciphertext(context, public_key)
# ckks.evaluator.add(encrypted_a, encrypted_b, encrypted_result)

# # Decrypt the result
# result = ckks.encoder.decode(encrypted_result)

# # Verify correctness
# assert result == [5.0, 7.0, 9.0, 0.0, 0.0, 0.0, 0.0, 0.0]
# """
# ```