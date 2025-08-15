# Import necessary libraries
import tenseal as ts
import numpy as np

# Initialize TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
context.generate_galois_keys()
# Define the input image and kernel
input_image = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
kernel = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]])

# Encrypt the input image
encrypted_image = ts.ckks_vector(context, input_image.flatten())

# Extract patches from the encrypted image
patches = ts.im2col_ciphertext(encrypted_image, 3, 3)

# Encrypt the kernel
encrypted_kernel = ts.ckks_vector(context, kernel.flatten())

# Perform matrix multiplication of patches and kernel
result = patches.dot(encrypted_kernel)

# Sum the results
result_sum = result.sum()

# Add bias if needed
bias = ts.ckks_vector(context, [0, 0, 0, 0, 0, 0, 0, 0, 0])
result_sum += bias

try:
    # Decrypt the result
    decrypted_result = result_sum.decrypt()
    # Print the decrypted result
    print(decrypted_result)
except Exception as e:
    print("Error during decryption:", e)
