# Import necessary libraries
from tenseal import CKKSContext, CKKSVector

# Create CKKS context
context = CKKSContext()

# Generate encryption keys
public_key, secret_key = context.keygen()

# Create two CKKS vectors
a = CKKSVector(context, [1.0, 2.0, 3.0, 4.0])
b = CKKSVector(context, [5.0, 6.0, 7.0, 8.0])

# Perform vector multiplication
c = a * b

# Return the snippet demonstrating vector multiplication
print("a:", a)
print("b:", b)
print("c = a * b:", c)
