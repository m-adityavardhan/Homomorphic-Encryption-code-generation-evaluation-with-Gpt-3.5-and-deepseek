import tenseal as ts
from random import randint

# Initialize context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2 ** 30
print("Global scale set")

def generateMatrix():
    # Generate a 10x10 matrix filled with random integers between -50 and 50
    return [[randint(-50, 50) for _ in range(10)] for __ in range(10)]

def encryptAndMultiplyMatrices(matrix1, matrix2):
    # Create an encrypted vector using Tenseal
    encryptedVector1 = [ts.bfv_vector(context, m) for m in matrix1]
    print("Encrypted first matrix")
    
    encryptedVector2 = [ts.bfv_vector(context, m) for m in matrix2]
    print("Encrypted second matrix")
  
    # Multiply matrices together
    product = []
    for i in range(len(encryptedVector1)):
        rowProduct = sum([a * b for a, b in zip(encryptedVector1[i], encryptedVector2[j]) for j in range(len(encryptedVector2))])
        product.append(rowProduct)
        
    return product

def main():
    # Generate three sets of matrices A, B, C
    A = generateMatrix()
    B = generateMatrix()
    C = generateMatrix()

    # Encrypt and multiply matrices A & B
    AB = encryptAndMultiplyMatrices(A, B)
    print("Multiplication of first two matrices done")

    # Encrypt and multiply resulting matrix with third matrix C
    ABC = encryptAndMultiplyMatrices(AB, C)
    print("Final multiplication done")

    # Decryption and printing results
    for vec in ABC:
        print(vec.decrypt())

if __name__ == "__main__":
    main()
