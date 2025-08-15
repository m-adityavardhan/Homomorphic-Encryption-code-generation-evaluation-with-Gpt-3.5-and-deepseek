# Import necessary libraries
import tenseal as ts

# Create a context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=4096,
    coeff_mod_bit_sizes=[40, 21, 21, 21, 21, 40]
)

context.global_scale = 2 ** 21
context.generate_galois_keys()

# Create vectors a and b
a = [1.0, 2.0, 3.0, 4.0]
b = [5.0, 6.0, 7.0, 8.0]

# Encrypt vectors a and b
enc_a = ts.ckks_vector(context, a)
enc_b = ts.ckks_vector(context, b)

# Perform vector addition
enc_c = enc_a + enc_b

# Decrypt the result
c = enc_c.decrypt()

# Print the decrypted result
print(c)

# Save the code to a Python file with explanations in comments
# with open('ckks_vector_addition.py', 'w') as file:
#     file.write("""
# # Import necessary libraries
# import tenseal as ts

# # Create a context
# context = ts.Context(
#     ts.SCHEME_TYPE.CKKS,
#     poly_modulus_degree=4096,
#     coeff_mod_bit_sizes=[40, 21, 21, 21, 21, 40]
# )

# context.global_scale = 2 ** 21
# context.generate_galois_keys()

# # Create vectors a and b
# a = [1.0, 2.0, 3.0, 4.0]
# b = [5.0, 6.0, 7.0, 8.0]

# # Encrypt vectors a and b
# enc_a = ts.ckks_vector(context, a)
# enc_b = ts.ckks_vector(context, b)

# # Perform vector addition
# enc_c = enc_a + enc_b

# # Decrypt the result
# c = enc_c.decrypt()

# # Print the decrypted result
# print(c)
# """)
# ```

# You can run this code in a Python environment to test CKKS vector addition using TenSEAL. The code encrypts two vectors `a` and `b`, adds them together, decrypts the result, and prints it. The final Python file `ckks_vector_addition.py` includes comments explaining each step for direct execution.