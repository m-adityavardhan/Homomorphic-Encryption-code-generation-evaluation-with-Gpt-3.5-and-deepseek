
# Import necessary libraries
import tenseal as ts

# Create TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=4096, coeff_mod_bit_sizes=[40, 21, 21, 21, 21, 40])

# Create encryption parameters
public_key, secret_key = context.keygen()
encryptor = ts.Encryptor(context, public_key)
decryptor = ts.Decryptor(context, secret_key)

# Encrypt input values
input_values_a = [1.0, 2.0, 3.0, 4.0]
input_values_b = [5.0, 6.0, 7.0, 8.0]
encrypted_input_a = encryptor.encrypt(ts.plain_tensor(input_values_a))
encrypted_input_b = encryptor.encrypt(ts.plain_tensor(input_values_b))

# Perform homomorphic multiplication
encrypted_result = encrypted_input_a * encrypted_input_b

# Decrypt the result
decrypted_result = decryptor.decrypt(encrypted_result)

# Print the result
print(decrypted_result)
