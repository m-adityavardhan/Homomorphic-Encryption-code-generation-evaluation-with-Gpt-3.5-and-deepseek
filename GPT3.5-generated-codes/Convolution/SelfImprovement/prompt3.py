import numpy as np
import tenseal as ts

try:
    # Initialize the TenSEAL context
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    context.global_scale = 2**40
    context.generate_galois_keys()
    # Define the input data (image) and the filter (kernel)
    image = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
    kernel = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]])

    if image.shape != kernel.shape:
        raise ValueError("Image and kernel dimensions do not match")

    # Encrypt the input data and the filter
    encrypted_image = ts.ckks_vector(context, image.flatten())
    encrypted_kernel = ts.ckks_vector(context, kernel.flatten())

    # Perform the convolution
    result = ts.conv2d(encrypted_image, encrypted_kernel, 3, 3)

    # Decrypt the result
    decrypted_result = result.decrypt()

    # Reshape the decrypted result back to a 2D array
    output = decrypted_result.reshape(image.shape)

    # Print the final output
    print(output)

except Exception as e:
    print(f"An error occurred: {e}")
