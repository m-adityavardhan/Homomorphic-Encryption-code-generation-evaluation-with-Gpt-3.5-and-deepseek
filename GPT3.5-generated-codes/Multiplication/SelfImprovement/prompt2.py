
import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
# Generate encryption keys

# Create plaintexts for inputs a and b
a = [1.0, 2.0, 3.0, 4.0]
b = [5.0, 6.0, 7.0, 8.0]

# Encrypt plaintexts
enc_a = ts.ckks_vector(context, a)
enc_b = ts.ckks_vector(context, b)

# Perform multiplication
enc_c = enc_a * enc_b

# Decrypt result
c = enc_c.decrypt()


# Decrypt result after rescaling
c_rescaled = enc_c.decrypt()

# Test correctness against c
print("Original result c:", c)
print("Rescaled result c:", c_rescaled)
