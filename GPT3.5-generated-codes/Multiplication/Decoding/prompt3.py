# Import necessary libraries
import tenseal as ts

# Create TenSEAL context with adjusted parameters
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
# Create encryption keys
context.generate_galois_keys()

# Encrypt input values a and b
a = [1.0, 2.0, 3.0, 4.0]
b = [2.0, 3.0, 4.0, 5.0]
enc_a = ts.ckks_vector(context, a)
enc_b = ts.ckks_vector(context, b)

# Perform multiplication
enc_c = enc_a * enc_b

# Decrypt and print the result
c = enc_c.decrypt()
print(c)
