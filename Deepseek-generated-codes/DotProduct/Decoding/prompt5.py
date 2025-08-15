# Import Tenseal and other required libraries
from tenseal import *
import numpy as np

def create_ckks_context(poly_modulus_degree):
    # Create a new context object which holds all parameters related to the encryption scheme
    ctx = Context(scheme_type=SchemeType.CKKS, poly_modulus_degree=poly_modulus_degree)
    
    # Generate a random secret key
    sk = SecretKey(ctx)
    
    # Generate an associated public key
    pk = PublicKey(sk)
    
    return ctx, sk, pk

def encrypt_vector(v, pk):
    encrypted_vectors = [pk.encrypt(x) for x in v]
    return encrypted_vectors

def compute_dot_product(ciphertexts1, ciphertexts2, coeff_modulus_bit_sizes):
    assert len(ciphertexts1) == len(ciphertexts2)
    result = 0
    for i in range(len(ciphertexts1)):
        result += ciphertexts1[i].dot(ciphertexts2[i], coeff_modulus_bit_sizes[i])
    return result

def main():
    vec_size = 5  # Vector size
    depth = 4   # Multiplicative depth
    poly_modulus_degrees = [2**depth + j*8 for j in range(vec_size)]  # Different polynomial modulus degrees
    coeff_modulus_bit_sizes = [[60, 30, 30, 30, 30]]*vec_size       # Coefficient modulus bit sizes

    plaintexts = []
    for _ in range(vec_size):
      plaintexts.append([np.random.randint(-10, 10) for __ in range(vec_size)])

    contexts, secrets, publics = zip(*[create_ckks_context(d) for d in poly_modulus_degrees])
    encrypted_plaintexts = [encrypt_vector(pt, publics[i]) for i, pt in enumerate(plaintexts)]

    results = []
    for i in range(vec_size-1):
        res = compute_dot_product(encrypted_plaintexts[i], encrypted_plaintexts[-1], coeff_modulus_bit_sizes[:i+1])
        results.append(res)
        
    final_result = sum(results).decrypt(secrets[0])
    print("Final Result : ",final_result )

if __name__=='__main__':
	main()
