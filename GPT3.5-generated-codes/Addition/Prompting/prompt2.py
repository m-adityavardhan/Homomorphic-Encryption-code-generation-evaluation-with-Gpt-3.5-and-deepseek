# Import necessary libraries
import tenseal as ts

# Create a TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=4096, coeff_mod_bit_sizes=[40, 21, 21, 21, 21, 40])

# Generate encryption keys
public_key, secret_key = context.keygen()

# Define a function to perform homomorphic addition
def homomorphic_addition(a, b):
    # Encrypt values a and b
    encrypted_a = ts.ckks_vector(context, a)
    encrypted_b = ts.ckks_vector(context, b)
    
    # Homomorphically add the encrypted values
    encrypted_result = encrypted_a + encrypted_b
    
    # Decrypt the result
    decrypted_result = encrypted_result.decrypt(secret_key)
    
    return decrypted_result

# List of testcases (a, b, c=a+b)
testcases = [(5.5, 3.2, 8.7), (10.1, 7.9, 18.0), (2.3, 4.5, 6.8)]

# Perform homomorphic addition for each testcase and compare with c
for a, b, c in testcases:
    result = homomorphic_addition([a], [b])
    print(f"Expected result: {c}, Homomorphic addition result: {result[0]}")