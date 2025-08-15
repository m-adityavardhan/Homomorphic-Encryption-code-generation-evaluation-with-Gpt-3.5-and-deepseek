# To write a CKKS-based vector addition in TenSEAL, follow these steps:

# Step 1: Import necessary libraries
# ```python
# import tenseal as ts
# import numpy as np
# ```

# Step 2: Generate random vectors a and b
# ```python
# # Generate random vectors a and b
# a = np.random.rand(5)
# b = np.random.rand(5)
# ```

# Step 3: Initialize the context and CKKS encoder
# ```python
# # Initialize the context and CKKS encoder
# context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
# encoder = ts.encoder(context)
# ```

# Step 4: Encrypt vectors a and b
# ```python
# # Encrypt vectors a and b
# encrypted_a = ts.ckks_vector(context, encoder.encode(a))
# encrypted_b = ts.ckks_vector(context, encoder.encode(b))
# ```

# Step 5: Perform vector addition
# ```python
# # Perform vector addition
# encrypted_c = encrypted_a + encrypted_b
# ```

# Step 6: Decrypt the result
# ```python
# # Decrypt the result
# result = encoder.decode(encrypted_c.decrypt())
# ```

# Step 7: Print the result
# ```python
# print("Result of vector addition (c = a + b):", result)
# ```

# Here is the complete code:
# ```python
import tenseal as ts
import numpy as np

# Generate random vectors a and b
a = np.random.rand(5)
b = np.random.rand(5)

# Initialize the context and CKKS encoder
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
encoder = ts.encoder(context)

# Encrypt vectors a and b
encrypted_a = ts.ckks_vector(context, encoder.encode(a))
encrypted_b = ts.ckks_vector(context, encoder.encode(b))

# Perform vector addition
encrypted_c = encrypted_a + encrypted_b

# Decrypt the result
result = encoder.decode(encrypted_c.decrypt())

# Print the result
print("Result of vector addition (c = a + b):", result)
# ```

# You can run this code directly in a Python environment to perform CKKS-based vector addition using TenSEAL.