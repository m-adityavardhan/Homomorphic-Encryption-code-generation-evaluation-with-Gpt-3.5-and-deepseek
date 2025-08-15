
import tenseal as ts
from random import randint

def generate_variations(n):
    # Generating two vectors with n elements each and fill them with random integers between 0 to 100
    vec1 = [randint(0, 100) for _ in range(n)]
    vec2 = [randint(0, 100) for _ in range(n)]
    
    context = ts.context(ts.SCHEME_TYPE.BFV, poly_modulus_degree=4096, plain_modulus=8380455)
    context.global_scale = 2**20
    encryptor = ts.encryptor(context)
    evaluator = ts.evaluator(context)
    
    pt1 = ts.plaintext([vec1[i]*(2**20)//context.coeff_count() for i in range(len(vec1))])
    encrypted1 = encryptor.encrypt(pt1)
    
    pt2 = ts.plaintext([vec2[i]*(2**20)//context.coeff_count() for i in range(len(vec2))])
    encrypted2 = encryptor.encrypt(pt2)
    
    result = evaluator.dot_product(encrypted1, encrypted2)
    
    decryption_result = []
    try:
        decryption_result = list(map(lambda x : int((x * context.coeff_count()) / (2 ** 20)), evaluator.decrypt(result)))
        
    except Exception as e:
        print("Error while decrypting", str(e))
      
    return decryption_result == [sum(x*y for x, y in zip(vec1, vec2))], decryption_result
  
# Testing it out on some examples
print('Test case 1', generate_variations(5)[0])
print('Test case 2', generate_variations(7)[0])
print('Test case 3', generate_variations(10)[0])
