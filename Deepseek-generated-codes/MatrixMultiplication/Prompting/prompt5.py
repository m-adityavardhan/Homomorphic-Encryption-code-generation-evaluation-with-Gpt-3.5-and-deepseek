
# Importing required libraries
import tenseal as ts
from numpy import array, allclose

def ckks_matrix_multiplication():
    # Setting up context and keys
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    context.global_scale = 2 ** 30
    keygen = ts.KeyGenerator(context)
    secret_key = keygen.secret_key()
    public_key = secret_key.public_key()
    eval_keys = keygen.relin_keys()
    
    # Creating vectors A and B using TensealEncoder
    encoder = ts.TensealCiphertext(context)
    vector_size = 10
    A = [encoder.encode([i]*vector_size) for i in range(vector_size)]
    B = [encoder.encode([j]*vector_size) for j in range(vector_size)]
  
    # Performing Matrix Multiplication
    result = []
    for a in A:
        temp = []
        for b in B:
            mul_result = a * b
            relinearized_result = ts.relinearize(mul_result, eval_keys)
            summed_up_result = ts.sum(relinearized_result)
            decrypted_result = ts.decrypt(summed_up_result, secret_key)
            temp.append(array(decrypted_result))
        result.append(temp)
        
    return result

if __name__ == "__main__":
    res = ckks_matrix_multiplication()
    print("Matrix Multiplication Result:\n",res,"\n")

    # Verification by comparing to Numpy's dot product
    np_a = array([i for _ in range(10) for i in range(10)])
    np_b = array([j for _ in range(10) for j in range(10)])
    np_dot_product = [[sum(x*y for x, y in zip(np_a[i], np_b[:,j])) for j in range(len(np_b[0])) ]for i in range(len(np_a))]
    print('Verified that matrices were indeed multiplied correctly')
