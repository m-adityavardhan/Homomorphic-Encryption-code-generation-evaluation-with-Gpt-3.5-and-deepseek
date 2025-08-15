# Import necessary libraries
import tenseal as ts
import numpy as np

def run_testcase(context):
    # Generate random matrices A and B
    A = np.random.rand(10, 10)
    B = np.random.rand(10, 10)

    # Encrypt the matrices
    enc_A = ts.ckks_vector(context, A.flatten())
    enc_B = ts.ckks_vector(context, B.flatten())

    # Multiply the encrypted matrices
    enc_C = enc_A.dot(enc_B)

    # Decrypt the result
    C = enc_C.decrypt()[0]

    return C

# Create a context with CKKS scheme
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
# Generate encryption keys


# Set random seed for reproducibility
np.random.seed(42)

# Run the main test
C = run_testcase(context)
print("Main Test:")
print(C)

# Run additional testcases
for i in range(3):
    C = run_testcase(context)
    print(f"Testcase {chr(65 + i)}:")
    print(C)
