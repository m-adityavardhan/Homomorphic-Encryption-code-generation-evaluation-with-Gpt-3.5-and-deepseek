import tenseal as ts

def encrypt_data(data, context, public_key):
    return data.encrypt(context, public_key)

def decrypt_data(data, secret_key):
    return data.decrypt(secret_key)

def add_encrypted_data(enc_a, enc_b):
    return enc_a + enc_b

def main():
    # Create TenSEAL context
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

    # Create encryption parameters
    public_key, secret_key = context.keygen()

    # Encrypt inputs a and b
    plain_a = ts.plain_tensor([1.0, 2.0, 3.0, 4.0])
    plain_b = ts.plain_tensor([5.0, 6.0, 7.0, 8.0])
    enc_a = encrypt_data(plain_a, context, public_key)
    enc_b = encrypt_data(plain_b, context, public_key)

    # Perform addition
    enc_c = add_encrypted_data(enc_a, enc_b)

    # Decrypt and compare sum to c
    dec_c = decrypt_data(enc_c, secret_key)
    c = plain_a + plain_b

    print("Original sum: ", c)
    print("Decrypted sum: ", dec_c)

if __name__ == "__main__":
    main()
