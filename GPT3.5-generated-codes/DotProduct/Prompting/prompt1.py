# To perform a CKKS-based dot product in TenSEAL for vectors (a, b) with c=a?b, you can follow these steps:

# 1. Import necessary libraries:
# ```python
# import tenseal as ts
# import numpy as np
# ```

# 2. Generate encryption parameters and context:
# ```python
# context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=4096, coeff_mod_bit_sizes=[40, 21, 21, 21, 21, 40])
# context.global_scale = 2**21
# context.generate_galois_keys()
# context.generate_relin_keys()
# ```

# 3. Create the vectors a and b:
# ```python
# a = np.array([1.0, 2.0, 3.0, 4.0])
# b = np.array([5.0, 6.0, 7.0, 8.0])
# ```

# 4. Encrypt the vectors a and b:
# ```python
# enc_a = ts.ckks_vector(context, a)
# enc_b = ts.ckks_vector(context, b)
# ```

# 5. Compute the dot product c=a?b:
# ```python
# enc_c = enc_a.dot(enc_b)
# ```

# 6. Decrypt the result and verify correctness:
# ```python
# dec_c = enc_c.decrypt()
# print(dec_c)
# ```

# 7. Full code with comments:
# ```python
import tenseal as ts
import numpy as np

# Generate encryption parameters and context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**21
context.generate_galois_keys()
context.generate_relin_keys()

# Create the vectors a and b
a = np.array([1.0, 2.0, 3.0, 4.0])
b = np.array([5.0, 6.0, 7.0, 8.0])

# Encrypt the vectors a and b
enc_a = ts.ckks_vector(context, a)
enc_b = ts.ckks_vector(context, b)

# Compute the dot product c=a?b
enc_c = enc_a.dot(enc_b)

# Decrypt the result and verify correctness
dec_c = enc_c.decrypt()
print(dec_c)
expected = sum(v1 * v2 for v1, v2 in zip(a, b))
print(f"Expected: {expected}")
