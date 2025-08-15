# Importing required libraries
import tenseal as ts
import numpy as np

def main():
    # Initializing context
    ctx = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    
    # Creating secret keys
    sk = ts.SecretKey(ctx)

    # Setting up public key based on secret key
    pk = ts.PublicKey(sk)

    # RelinKeys are used for relinearization
    rlk = ts.RelinKeys(pk)

    # Encrypting data
    A = [[5,3], [2,7]]
    B = [[8,-2], [-3,6]]

    enc_matrix_a = ts.ckks_vector(ctx, [x for sublist in A for x in sublist])
    enc_matrix_b = ts.ckks_vector(ctx, [x for sublist in B for x in sublist])

    # Matrix Multiplication
    result = ts.dot(enc_matrix_a, enc_matrix_b).decrypt()

    print("Matrix after multiplication: ",result)

if __name__ == "__main__":
    main()
