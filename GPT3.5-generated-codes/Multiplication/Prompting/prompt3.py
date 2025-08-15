# To build a homomorphic multiplier in TenSEAL using CKKS, we will follow these steps:

# 1. Import necessary libraries:
# ```python
# import tenseal as ts
# ```

# 2. Create a context with CKKS scheme:
# ```python
# context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=4096, coeff_mod_bit_sizes=[40, 21, 21, 21, 21, 40])
# context.global_scale = 2**40
# ```

# 3. Create plaintexts for input values a and b:
# ```python
# a = [1.5, 2.5, 3.5, 4.5]
# b = [2.0, 3.0, 4.0, 5.0]

# plain_a = ts.plain_tensor(context, a)
# plain_b = ts.plain_tensor(context, b)
# ```

# 4. Encrypt the plaintexts:
# ```python
# enc_a = ts.encrypt(context, plain_a)
# enc_b = ts.encrypt(context, plain_b)
# ```

# 5. Perform homomorphic multiplication:
# ```python
# enc_c = enc_a * enc_b
# ```

# 6. Decrypt the result:
# ```python
# plain_c = ts.decrypt(context, enc_c)
# ```

# 7. Verify the result matches the expected value c:
# ```python
# expected_c = [a[i] * b[i] for i in range(len(a))]
# print("Expected c:", expected_c)
# print("Decrypted c:", plain_c)
# ```

# Putting it all together:
# ```python
import tenseal as ts

context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()

a = [1.5, 2.5, 3.5, 4.5]
b = [2.0, 3.0, 4.0, 5.0]

plain_a = ts.plain_tensor(context, a)
plain_b = ts.plain_tensor(context, b)

enc_a = ts.encrypt(context, plain_a)
enc_b = ts.encrypt(context, plain_b)

enc_c = enc_a * enc_b

plain_c = ts.decrypt(context, enc_c)

expected_c = [a[i] * b[i] for i in range(len(a))]
print("Expected c:", expected_c)
print("Decrypted c:", plain_c)
