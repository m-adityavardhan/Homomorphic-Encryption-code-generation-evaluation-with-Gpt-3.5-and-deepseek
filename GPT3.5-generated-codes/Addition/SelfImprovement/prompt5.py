# Import necessary libraries
import tenseal as ts

def perform_homomorphic_addition(a, b):
    # Create TenSEAL context
    context = ts.context(ts.SCHEME_TYPE.CKKS, 
                     poly_modulus_degree=8192, 
                     coeff_mod_bit_sizes=[60, 40, 40, 60])


    context.global_scale = 2**40
    context.generate_galois_keys()


    # Encrypt input values a and b
    encrypted_a = ts.ckks_vector(context, [a])
    encrypted_b = ts.ckks_vector(context, [b])

    # Set scale based on input values
    scale = max(2**40, max(abs(a), abs(b)))
    encrypted_a.scale = scale
    encrypted_b.scale = scale

    # Perform homomorphic addition
    encrypted_c = encrypted_a + encrypted_b

    # Decrypt the result
    c = encrypted_c.decrypt()[0]
    return c

# Test the function
a = 5
b = 3
result = perform_homomorphic_addition(a, b)
print("Homomorphic addition result:", result)
