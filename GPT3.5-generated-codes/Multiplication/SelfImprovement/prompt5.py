# Import necessary libraries
import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=4096, coeff_mod_bit_sizes=[60, 40, 40, 60])

context.global_scale = 2**40
context.generate_galois_keys()

# Encrypt inputs a and b
a = [1.0, 2.0, 3.0, 4.0]
b = [5.0, 6.0, 7.0, 8.0]

# Ensure batch sizes are the same
if len(a) != len(b):
    raise ValueError("Batch sizes of input vectors must be the same")

encrypted_a = ts.ckks_vector(context, a)
encrypted_b = ts.ckks_vector(context, b)

# Rescale input vectors to ensure proper scale for multiplication
encrypted_a.rescale(2**40)
encrypted_b.rescale(2**40)

# Perform multiplication
encrypted_result = encrypted_a * encrypted_b

# Decrypt result
result = encrypted_result.decrypt()
print(result)
