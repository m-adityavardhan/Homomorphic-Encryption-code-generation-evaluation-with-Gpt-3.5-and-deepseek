import tenseal as ts
from numpy import array, matmul
# Create some context using default parameters
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
# Set the scale to ensure that all numbers are within [-10000, 10000]
scale = 536870912 # 2^29 which is close enough to 10000
context.set_scale(scale)
print("Scale: ", context.get_scale())
# Generate two random matrices A and B
A = [array([[i+j*1j for i in range(10)] for j in range(10)]) for _ in range(2)]
B = [array([[i+j*1j for i in range(10)] for j in range(10)]) for _ in range(2)]
# Convert them from lists of arrays to tensors
A = ts.ckks_vector(context, A)
B = ts.ckks_vector(context, B)
# Perform the actual computation
C = []
for a, b in zip(A, B):
    c = a @ b   # This line replaces "matmul(a, b)" because Tenseal supports complex number arithmetic natively
    C.append(c)
# Print out results
for c in C:
    print(f'{c}\n')
