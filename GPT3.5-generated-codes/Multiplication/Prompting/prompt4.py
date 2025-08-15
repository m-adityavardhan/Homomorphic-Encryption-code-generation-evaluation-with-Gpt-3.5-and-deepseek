# Import necessary libraries
import numpy as np
import tenseal as ts

# Create a TenSEAL context with CKKS scheme
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
# Generate encryption keys
context.generate_galois_keys()

# Define input arrays a and b
a = np.array([1.0, 2.0, 3.0, 4.0])
b = np.array([5.0, 6.0, 7.0, 8.0])

# Encrypt arrays a and b
encrypted_a = ts.ckks_vector(context, a)
encrypted_b = ts.ckks_vector(context, b)

# Homomorphically multiply encrypted arrays a and b
encrypted_product = encrypted_a * encrypted_b

# Decrypt the product
decrypted_product = encrypted_product.decrypt()

# Compare decrypted product to c=a*b
c = a * b
print("Decrypted product: ", decrypted_product)
print("Expected product: ", c)
