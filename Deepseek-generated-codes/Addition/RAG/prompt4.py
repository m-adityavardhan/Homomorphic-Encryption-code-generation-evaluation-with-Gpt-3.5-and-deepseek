import numpy as np
import tenseal as ts

def add_vectors():
    # Initialize context
    context = ts.Context()
    
    # Set parameters to highest level possible
    # This will increase computation speed but also memory usage
    context.set_context(ts.SCHEME_TYPE.CKKS)
    scale = 2 ** 20
    context.set_scale(scale)

    # Define two lists of numbers
    plain_vec1 = [1.0, 2.0, 3.0, 4.0]
    plain_vec2 = [5.0, 6.0, 7.0, 8.0]

    # Encrypt the first list of numbers using CKKS encryption scheme
    enc_vec1 = ts.ckks_vector(context, plain_vec1)

    # Encrypt the second list of numbers using CKKS encryption scheme
    enc_vec2 = ts.ckks_vector(context, plain_vec2)

    # Add encrypted vectors together
    result = enc_vec1 + enc_vec2

    # Decrypt results back into regular python data structure
    decrypted_result = result.decrypt()

    # Calculate expected output by simply summing corresponding elements in input arrays
    expected = [sum(x) for x in zip(plain_vec1, plain_vec2)]

    # Check if actual output matches expected output within some tolerance
    is_close = np.allclose(decrypted_result, expected, rtol=1e-1)

    return is_close

