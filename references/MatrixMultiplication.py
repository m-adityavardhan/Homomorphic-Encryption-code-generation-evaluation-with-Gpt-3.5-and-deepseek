import tenseal as ts
import numpy as np

context = ts.context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2**40
context.generate_galois_keys()

matrix = [
    [1.0, 2.0, 3.0],
    [4.0, 5.0, 6.0],
    [7.0, 8.0, 9.0]
]
plain_vec = [2.0, 1.0, 3.0]
transposed_matrix = np.transpose(matrix)

enc_vec = ts.ckks_vector(context, plain_vec)

cipher_rows = []
for row in transposed_matrix:
    enc_column = ts.ckks_vector(context, row)
    row_sum_cipher = (enc_vec * enc_column).sum()
    cipher_rows.append(row_sum_cipher)

decrypted_result = [c.decrypt()[0] for c in cipher_rows]
print(f"Result:   {decrypted_result}")

expected = np.dot( np.array(plain_vec),np.array(matrix)).tolist()
print(f"Expected: {expected}")

is_close = np.allclose(decrypted_result, expected, rtol=1e-1)
print(f"Is correct: {is_close}")
