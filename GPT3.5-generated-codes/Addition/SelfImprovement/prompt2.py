import tenseal as ts

def ckks_adder(a, b):
    # Create TenSEAL context
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=4096, coeff_mod_bit_sizes=[60, 40, 40, 60])

    # Generate encryption keys
    public_key, secret_key = context.keygen()

    # Encrypt the test values
    encrypted_a = ts.ckks_vector(context, [a])
    encrypted_b = ts.ckks_vector(context, [b])

    # Perform addition
    encrypted_sum = encrypted_a + encrypted_b

    # Decrypt the result
    result = encrypted_sum.decrypt(secret_key)

    return result[0]

def main():
    a = 5
    b = 7

    result = ckks_adder(a, b)

    # Print the result
    print("Result of addition:", result)

    # Check the correctness of the result
    assert result == a + b, "Incorrect addition result"

    print("Addition result is correct!")

if __name__ == "__main__":
    main()
