# Import necessary libraries
import tenseal as ts

try:
    # Create TenSEAL context
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    context.global_scale = 2**40
    context.generate_galois_keys()
    # Generate initial CKKS multiplication snippet
    a = [1.0, 2.0, 3.0, 4.0]
    b = [2.0, 3.0, 4.0, 5.0]
    cipher_a = ts.ckks_vector(context, a)
    cipher_b = ts.ckks_vector(context, b)
    cipher_c = cipher_a * cipher_b

    # Decrypt the result
    result = cipher_c.decrypt()

    # Verify the product
    expected_result = [a[i] * b[i] for i in range(len(a))]
    assert result == expected_result, "Error: Product does not match expected result"

    # Print the result
    print("Product: ", result)

except Exception as e:
    print("An error occurred:", e)
