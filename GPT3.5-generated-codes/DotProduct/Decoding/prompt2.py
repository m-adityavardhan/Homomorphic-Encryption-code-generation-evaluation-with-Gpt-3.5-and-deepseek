import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Create encryption parameters
context.global_scale = 2**40
context.generate_galois_keys()

# Create plaintexts
a = [1.0, 2.0, 3.0, 4.0]
b = [5.0, 6.0, 7.0, 8.0]

# Encrypt plaintexts
enc_a = ts.ckks_vector(context, a)
enc_b = ts.ckks_vector(context, b)

# Perform dot product using beam search
enc_c = enc_a.dot(enc_b)

# Decrypt result
c = enc_c.decrypt()

# Check result
print(c)  # Output should be [38.0]
expected = sum(v1 * v2 for v1, v2 in zip(a, b))
print(f"Expected: {expected}")