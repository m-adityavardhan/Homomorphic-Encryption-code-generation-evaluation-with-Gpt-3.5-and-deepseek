import tenseal as ts
from random import randint

def generate_random_poly(context):
    coeffs = [randint(-100, 100) for _ in range(2)] # Generate two coefficients between -100 and 100
    return context.encode(coeffs)

# Set up Tenseal Context
context = ts.Context()
context.set_context_params(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
public_key = context.generate_public_key()
secret_key = context.secret_key
encryptor = ts.Encryptor(context, public_key)
evaluator = ts.Evaluator(context)
decryptor = ts.Decryptor(context, secret_key)

n = 5 # Matrix dimension
A = [[generate_random_poly(context) for _ in range(n)] for _ in range(n)]
B = [[generate_random_poly(context) for _ in range(n)] for _ in range(n)]
C = [[None]*n for _ in range(n)]

for i in range(n):
    for j in range(n):
        summands = []
        for k in range(n):
            aik = evaluator.multiply_plain(A[i][k], B[k][j])
            summands.append(aik)
        
        Cijs = evaluator.add_many(summands)
        C[i][j] = Cijs

print("Matrix C:")
for row in C:
    print([round(x.decrypt()) for x in row])
