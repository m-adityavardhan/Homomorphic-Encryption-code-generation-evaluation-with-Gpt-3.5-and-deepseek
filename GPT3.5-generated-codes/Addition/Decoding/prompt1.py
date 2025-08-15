# Import necessary libraries
import tenseal as ts

# Create TenSEAL context
context = ts.Context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2 ** 40

# Create encryption parameters

# Encrypt values a and b
a = [1.0, 2.0, 3.0, 4.0]
b = [5.0, 6.0, 7.0, 8.0]
enc_a = ts.ckks_vector(context, a)
enc_b = ts.ckks_vector(context, b)

# Homomorphically add encrypted vectors
enc_c = enc_a + enc_b

# Decrypt and compare with c
dec_c = enc_c.decrypt()[0]
c = [6.0, 8.0, 10.0, 12.0]

# Check if decrypted result matches expected result c
if dec_c == c:
    print("Decrypted result matches expected result c")
else:
    print("Decrypted result does not match expected result c")
