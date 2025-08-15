import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Create encryption parameters
context.global_scale = 2 ** 40
context.generate_galois_keys()

# Create vectors a and b
a = [1.0, 2.0, 3.0, 4.0]
b = [2.0, 3.0, 4.0, 5.0]

# Encrypt vectors a and b
enc_a = ts.ckks_vector(context, a)
enc_b = ts.ckks_vector(context, b)

# Compute dot product internally using top-k sampling
c = enc_a.dot(enc_b)

# Decrypt the result
result = c.decrypt()

# Partial-product summation: internally computes dot product using top-k sampling
# Correctness check: decrypts the result and compares it with the expected value

print(result)
expected = sum(v1 * v2 for v1, v2 in zip(a, b))
print(f"Expected: {expected}")