# Import necessary libraries
import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Generate encryption keys
context.global_scale = 2**40
context.generate_galois_keys()


# Encrypt input values
input_value_a = 5.0
input_value_b = 3.0
encrypted_a = ts.ckks_vector(context, [input_value_a])
encrypted_b = ts.ckks_vector(context, [input_value_b])

# Perform addition using CKKS
try:
    encrypted_c = encrypted_a + encrypted_b
except Exception as e:
    print(f"Error during addition: {e}")
    exit(1)

# Decrypt the result
try:
    result = encrypted_c.decrypt()[0]
except Exception as e:
    print(f"Error during decryption: {e}")
    exit(1)

# Print the result
print(f"The result of {input_value_a} + {input_value_b} is {result}")
