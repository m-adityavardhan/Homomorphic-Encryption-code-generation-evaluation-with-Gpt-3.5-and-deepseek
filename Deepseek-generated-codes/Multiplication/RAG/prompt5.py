import tenseal as ts
from random import randint

def main():
    # Setup Tenseal Context
    # The parameters are set to match those used by Microsoft SEAL's BFV example.
    # This is not suitable for CKKS but it will work fine for demonstrating how things fit together.
    # In practice, we would need to use more complex parameter sets or generate them ourselves.
    # We can change these values according to our needs. Here they have been chosen arbitrarily.
    # For CKKS encryption scheme, we should choose larger 'poly_modulus_degree', smaller 'coeff_mod_bit_size'.
    # Also note that global scale has no effect on CKKS since there is no inherent noise introduced during encoding/decoding process.
    context = ts.Context(ts.SCHEME_TYPE.BFV, poly_modulus_degree=2 ** 14, coeff_mod_bit_sizes=[60])
    
    # Generate keys
    public_key, secret_key = ts.KeyGenerator(context).generate()

    # Create some vectors to be multiplied
    vec1 = [randint(-100, 100) for _ in range(10)]
    vec2 = [randint(-100, 100) for _ in range(10)]

    print("Vector 1: ", vec1)
    print("Vector 2: ", vec2)

    # Encrypt the vectors using the generated keys
    encrypted_vec1 = ts.bfv_vector(context, vec1)
    encrypted_vec2 = ts.bfv_vector(context, vec2)

    # Multiply the two encrypted vectors
    product = encrypted_vec1 * encrypted_vec2

    # Decrypt the resulting vector
    decrypted_product = product.decrypt()

    print("Decrypted Product: ", decrypted_product)

if __name__ == "__main__":
    main()
# ```
# This script demonstrates basic usage of TenSEAL for performing homomorphic operations over integer data types. It uses the BFV (Brakerski-Fan-Guruswami) encryption scheme which allows addition and subtraction while keeping the results within an integer domain. Note however that this isn't appropriate for all applications - if real numbers between [-1, 1] are required then another encryption scheme like CKKS might be better suited.

# The `main` function first creates a new Tenseal context using the BFV encryption scheme and specific parameters. Then it generates public and private keys from these parameters. Next, it creates two lists of integers, both of length ten. These represent the input vectors to be multiplied. Each list is populated with randomly selected integers between -100 and +100. Finally, the program prints out the original unencrypted vectors before their multiplication operation. Afterwards, the vectors are encrypted using the previously created keys and the multiplication operation is performed. The final step involves decryption of the resulting product vector back into its original form so it can be printed out.

# Please replace the encryption scheme type SCHEME_TYPE.BFV with SCHEME_TYPE.CKKS when working with CKKS. And adjust the polynomial modulus degree and coefficient bit size accordingly.
# Also remember to install the package using pip command :pip install tenseal==1.0.0rc1
# '''

# RAG 1: Importing the Tenseal module
# rag1 = '''import tenseal as ts'''

# # RAG 2 & 3: Creating encrypted vectors
# rag2_3 = '''
# context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
# plain_vec1 = [1.0, 2.0, 3.0, 4.0]
# plain_vec2 = [5.0, 6.0, 7.0, 8.0]
# enc_vec1 = ts.ckks_vector(context, plain_vec1)
# enc_vec2 = ts.ckks_vector(context, plain_vec2)
# '''

# # RAG 4: Setting up the Scheme Type
# rag4 = '''scheme_type = ts.SCHEME_TYPE.CKKS'''

# # RAG 5: Performing Multiplication Operation
# rag5 = '''result = enc_vec1 * enc_vec2'''

# # RAG 6: Defining Coefficient Moduli Bit Sizes
# rag6 = '''coeff_mod_bit_sizes=[60, 40, 40, 60]'''

# # RAG 7: Calculating Expected Result
# rag7 = '''expected = [v1 * v2 for v1, v2 in zip(plain_vec1, plain_vec2)]'''

# # RAG 8: Changing Second Vector Values
# rag8 = '''plain_vec2 = [5.0, 6.0, 7.0, 8.0]'''

# # RAG