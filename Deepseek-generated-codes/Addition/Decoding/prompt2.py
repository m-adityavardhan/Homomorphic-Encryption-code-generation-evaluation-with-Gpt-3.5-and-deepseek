import tenseal as ts
from random import randint

# Initialize context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2 ** 30

# Generating two vectors of size n filled with random integers between -50 and 50
n = 16
vecA = [randint(-50, 50) for _ in range(n)]
vecB = [randint(-50, 50) for _ in range(n)]

# Creating Tensor objects from these lists
tensorA = ts.Tensor(context, vecA)
tensorB = ts.Tensor(context, vecB)

# Addition operation on tensors
result = tensorA + tensorB

# Converting result back into list format
resList = result.tolist()
print("Result:", resList)
