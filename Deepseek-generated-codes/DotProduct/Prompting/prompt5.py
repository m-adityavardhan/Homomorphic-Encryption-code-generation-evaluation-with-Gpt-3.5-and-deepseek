# Importing required libraries
import tenseal as ts
from torch import tensor

# Creating tensors 'a' and 'b'. Here we assume they are 1D vectors of length n.
n = 5 # You can change this value according to your needs
a = tensor([i for i in range(n)]).float()
b = tensor([2*i+3 for i in range(n)]).float()

# Initializing Tenseal context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**30

# Encrypting our tensors using Tenseal
enc_a = ts.ckks_vector(context, a.tolist())
enc_b = ts.ckks_vector(context, b.tolist())

# Performing Dot Product operation on encrypted data
ciphertext_dotproduct = enc_a * enc_b

# Decryption of resultant ciphertext back into plaintext
dec_result = ciphertext_dotproduct.decrypt().tolist()

print("Decrypted Result: ", dec_result)

# Verification by calculating actual dot product manually
actual_dot_prod = (a * b).sum().item()
print('Actual Dot Product: ', actual_dot_prod)
