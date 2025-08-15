# Import necessary libraries
import tenseal as ts

try:
    # Create TenSEAL context
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

    # Create encryption parameters
    public_key, secret_key = context.keygen()
    encryptor = ts.Encryptor(context, public_key)
    decryptor = ts.Decryptor(context, secret_key)

    # Create input vectors a and b
    a = [1.0, 2.0, 3.0, 4.0]
    b = [2.0, 3.0, 4.0, 5.0]

    # Encrypt input vectors
    enc_a = encryptor.encrypt(ts.plain_tensor(a))
    enc_b = encryptor.encrypt(ts.plain_tensor(b))

    # Compute dot product c = a * b and sum the partial products
    enc_c = enc_a.dot(enc_b).sum(axis=0)

    # Decrypt the result
    decrypted_result = decryptor.decrypt(enc_c)

    # Print the decrypted result
    print(decrypted_result)

except Exception as e:
    print(f"An error occurred: {e}")
