# Import necessary libraries
import tenseal as ts

# Initialize context with default parameters
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.generate_galois_keys()

# Define input vectors a and b
a = [1.0, 2.0, 3.0, 4.0]
b = [5.0, 6.0, 7.0, 8.0]

# Generate multiple variations of dot product by adjusting scale and polynomial modulus
for scale in [2**40, 2**50, 2**60]:
    context.global_scale = scale
    encrypted_a = ts.ckks_vector(context, a)
    encrypted_b = ts.ckks_vector(context, b)
    encrypted_result = encrypted_a.dot(encrypted_b)
    decrypted_result = encrypted_result.decrypt()
    print(f"Dot product with scale {scale}: {decrypted_result}")
expected = sum(v1 * v2 for v1, v2 in zip(a, b))
print(f"Expected: {expected}")
# Testing the dot product calculation
# a = [1.0, 2.0, 3.0, 4.0]
# b = [5.0, 6.0, 7.0, 8.0]
# c = a.dot(b)
# print(c)
