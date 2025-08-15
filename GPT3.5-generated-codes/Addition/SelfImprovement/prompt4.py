import tenseal as ts

def encrypt_decrypt_add(context, public_key, secret_key, encoder, encryptor, decryptor, a, b):
    # Encrypt inputs a and b
    encrypted_a = encryptor.encrypt(encoder.encode([a]))
    encrypted_b = encryptor.encrypt(encoder.encode([b]))

    # Add encrypted inputs
    encrypted_c = encrypted_a + encrypted_b

    # Decrypt result
    result = decryptor.decrypt(encrypted_c)
    result_plain = encoder.decode(result)

    return result_plain

def main():
    # Generate encryption keys
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    secret_key = context.secret_key()
    public_key = context.public_key()

    # Create CKKS encoder and encryptor
    encoder = ts.encoder.CKKSEncoder(context)
    encryptor = ts.encryptor.CKKSEncryptor(context, public_key)
    decryptor = ts.decryptor.CKKSDecryptor(context, secret_key)

    a = 5
    b = 7

    result_plain = encrypt_decrypt_add(context, public_key, secret_key, encoder, encryptor, decryptor, a, b)

    # Print the decrypted result
    print("Decrypted result: {}".format(result_plain))

if __name__ == "__main__":
    main()
