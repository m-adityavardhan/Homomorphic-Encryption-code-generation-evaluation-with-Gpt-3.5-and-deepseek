# To perform floating-point multiplication under CKKS in TenSEAL, we need to follow these steps:

# 1. Import necessary libraries and modules:
# ```python
# import torch
# from tenseal import CKKSContext, CKKSEncoder, CKKSEvaluator
# ```

# 2. Initialize CKKS context, encoder, and evaluator:
# ```python
# context = CKKSContext()
# encoder = CKKSEncoder(context)
# evaluator = CKKSEvaluator(context)
# ```

# 3. Generate encryption keys:
# ```python
# public_key, secret_key = context.keygen()
# ```

# 4. Encrypt the input values `a` and `b`:
# ```python
# a = torch.tensor([a])
# b = torch.tensor([b])

# encrypted_a = encoder.encode(a)
# encrypted_b = encoder.encode(b)
# ```

# 5. Perform multiplication on the encrypted values:
# ```python
# encrypted_result = evaluator.multiply(encrypted_a, encrypted_b)
# ```

# 6. Decrypt the result and decode it:
# ```python
# decrypted_result = encoder.decode(evaluator.decrypt(encrypted_result))
# ```

# 7. Check the correctness of the result by comparing it to the expected value `c`:
# ```python
# if decrypted_result == c:
#     print("Multiplication is correct")
# else:
#     print("Multiplication is incorrect")
# ```

# Putting it all together, here is the complete code snippet:
# ```python
import torch
from tenseal import CKKSContext, CKKSEncoder, CKKSEvaluator

# Initialize CKKS context, encoder, and evaluator
context = CKKSContext()
encoder = CKKSEncoder(context)
evaluator = CKKSEvaluator(context)

# Generate encryption keys
public_key, secret_key = context.keygen()

# Encrypt the input values a and b
a = 3.0
b = 4.0
c = a * b

encrypted_a = encoder.encode(torch.tensor([a]))
encrypted_b = encoder.encode(torch.tensor([b]))

# Perform multiplication on the encrypted values
encrypted_result = evaluator.multiply(encrypted_a, encrypted_b)

# Decrypt the result and decode it
decrypted_result = encoder.decode(evaluator.decrypt(encrypted_result))

# Check the correctness of the result
if decrypted_result == c:
    print("Multiplication is correct")
else:
    print("Multiplication is incorrect")
