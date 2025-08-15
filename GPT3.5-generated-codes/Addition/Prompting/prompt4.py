# Import necessary libraries
import tenseal as ts

# Define the function for CKKS-based addition
def ckks_addition(a, b):
    # Create a TenSEAL context
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    context.global_scale = 2**40
    context.generate_galois_keys()

    # Encrypt the input values a and b
    encrypted_a = ts.ckks_vector(context, a)
    encrypted_b = ts.ckks_vector(context, b)

    # Add the encrypted values
    encrypted_c = encrypted_a + encrypted_b

    # Decrypt the result
    decrypted_c = encrypted_c.decrypt()

    return decrypted_c

# Define the test cases
a = [1.5, 2.5, 3.5]
b = [4.5, 5.5, 6.5]

# Call the CKKS-based addition function
result = ckks_addition(a, b)

# Verify the result
expected_result = [a[i] + b[i] for i in range(len(a))]
print("Expected result:", expected_result)
print("Actual result:", result)
