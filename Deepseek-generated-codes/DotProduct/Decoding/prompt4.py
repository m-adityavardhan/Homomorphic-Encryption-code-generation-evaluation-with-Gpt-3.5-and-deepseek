
import tenseal as ts
from random import randint

def generate_random_poly(context):
    return [randint(-1024, 1024) for _ in range(context.first_context_data().chain_index)]

# Create Tenseal context with specific parameters
coeff_modulus = [60] # Coefficient modulus choice
plain_modulus = 8191   # Plaintext modulus p: 2^p
security_level = 128  # Security level
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=2**15, coeff_mod_bit_sizes=coeff_modulus, plain_modulus=plain_modulus)
context.generate_galois_keys()

# Generate two vectors of size N each
N = 10
vec_a = ts.ckks_vector(context, generate_random_poly(context))
vec_b = ts.ckks_vector(context, generate_random_poly(context))

# Compute their inner product using Tenseal's built-in function
result = vec_a @ vec_b
print("Inner Product Result : ", result.decrypt())

