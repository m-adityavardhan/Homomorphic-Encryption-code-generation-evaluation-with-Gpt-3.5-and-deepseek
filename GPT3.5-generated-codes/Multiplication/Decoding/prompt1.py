# Import necessary libraries
import tenseal as ts

# Create TenSEAL context
context = ts.context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2 ** 21
context.generate_galois_keys()

# Create vectors a and b
a = [1.5, 2.5, 3.5, 4.5]
b = [2.0, 3.0, 4.0, 5.0]

# Encrypt vectors a and b
enc_a = ts.ckks_vector(context, a)
enc_b = ts.ckks_vector(context, b)

# Perform vector multiplication
enc_c = enc_a * enc_b

# Decrypt the result
c = enc_c.decrypt()

# Verify the result
print("Decrypted product: ", c)
