import tenseal as ts

def dot_product(a, b, context):
    """
    Compute the dot product of two vectors using CKKS encryption.

    Parameters:
    a (list): Input vector a.
    b (list): Input vector b.
    context (tenseal.Context): Encryption context.

    Returns:
    float: Dot product of the input vectors.
    """
    # Encrypt vectors a and b
    enc_a = ts.ckks_vector(context, a)
    enc_b = ts.ckks_vector(context, b)
    
    # Compute dot product
    dot_product_encrypted = enc_a.dot(enc_b)
    
    # Decrypt the result
    result = dot_product_encrypted.decrypt()
    
    return result

# Test the function
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
a = [1.0, 2.0, 3.0, 4.0]
b = [2.0, 3.0, 4.0, 5.0]
result = dot_product(a, b, context)
print("Dot product result:", result)
expected = sum(v1 * v2 for v1, v2 in zip(a, b))
print(f"Expected: {expected}")