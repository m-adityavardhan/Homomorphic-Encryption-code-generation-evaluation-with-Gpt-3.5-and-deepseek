
import tenseal as ts
import numpy as np

context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
secret_key = context.secret_key()
public_key = context.public_key()

a = np.array([1.0, 2.0, 3.0, 4.0])
b = np.array([5.0, 6.0, 7.0, 8.0])

encrypted_a = ts.ckks_vector(context, a)
encrypted_b = ts.ckks_vector(context, b)

encrypted_c = encrypted_a * encrypted_b

result = encrypted_c.decrypt(secret_key)

c = a * b
print("Decrypted result:", result)
print("Expected result:", c)
