import tenseal as ts
import numpy as np


context = ts.context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2**40
context.generate_galois_keys()

plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

product = enc_vec1 * enc_vec2
result = product.sum()

decrypted_result = result.decrypt()
print(f"Result: {decrypted_result}")

expected = sum(v1 * v2 for v1, v2 in zip(plain_vec1, plain_vec2))
print(f"Expected: {expected}")

is_close = np.isclose(decrypted_result[0], expected, rtol=1e-1)
print(f"Is correct: {is_close}")
