# Initialize Tenseal context and keys
import tenseal as ts
context = ts.Context(ts.SCHEME_TYPE.BFV)
poly_modulus_degree = 4096
coeff_mod_bit_sizes = [50, 30, 20] # bit sizes of moduli primes
plain_scale = 2^30

context.global_scale = plain_scale
context.generate_galois_keys()

def generate_matrix():
    """Generate a random 10x10 matrix"""
    return [[randint(-10, 10) for _ in range(10)] for __ in range(10)]

def encrypt_matrices(mat):
    """Encrypt matrices A, B using Tenseal"""
    encrypted_matrices = []
    
    for m in mat:
        vec = ts.ckks_vector(context, m)
        encrypted_matrices.append(vec)
        
    return encrypted_matrices

def multiply_encrypted_matrices(a, b):
    """Multiply two encrypted matrices together."""
    result = a[0].dot(b[0])
    for i in range(1, len(a)):
        result += a[i].dot(b[i])
    return result

def main():
    # Generate three 10x10 matrices A, B, C
    matrices = [generate_matrix(), generate_matrix(), generate_matrix()]
  
    # Encrypt matrices A, B
    encrypted_matrices = encrypt_matrices(matrices[:2])
      
    # Multiply matrices A and B together
    product = multiply_encrypted_matrices(*encrypted_matrices)
     
    # Decrypt the resulting ciphertext
    decrypted_result = ts.decrypt(product)
    
    # Compare this to matrix C
    print("Decryption Result:\n", decrypted_result)
    print("\nMatrix C:\n", matrices[-1])
    print("\nAre they equal? ", decrypted_result == matrices[-1])

if __name__== "__main__":
  main()#!/usr/bin/env python

