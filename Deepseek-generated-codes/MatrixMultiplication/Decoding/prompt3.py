

# Create two vectors A and B for testing purposes
import tenseal as ts
n = 1024  # vector size
scale = pow(2, 35)  
context_list = []
for i in range(60):
    context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60 + i*5] * 8192 )
    context.global_scale = scale << i
    context_list.append((context,i))
    
best_score = 1e10
best_index = 0
for index,(context,i) in enumerate(context_list):
    print("Testing ",i,"th degree")
    encryptor = ts.Encryptor(context)
    evaluator = ts.Evaluator(context)
    sk = ts.SecretKey(context)
    pk = sk.relin_keys()
    encoder = ts.CKKSEncoder(context)

    vec_a = [randint(-50, 50) for _ in range(n)]
    vec_b = [randint(-50, 50) for _ in range(n)]

    plaintext_a = ts.Plaintext(encoder.encode(vec_a))
    ciphertext_a = encryptor.encrypt(plaintext_a)

    plaintext_b = ts.Plaintext(encoder.encode(vec_b))
    ciphertext_b = encryptor.encrypt(plaintext_b)

    result = evaluator.multiply_many(ciphertext_a, ciphertext_b)
    result = evaluator.relinearize_new(result, pk)
    result = evaluator.rescale(result)

    plaintext_result = ts.Plaintext()
    decryptor = ts.Decryptor(context, sk)
    decryptor.decrypt(result, plaintext_result)
    decoded_result = encoder.decode(plaintext_result)

    score = sum([abs(x - y)**2 for x,y in zip(vec_a, decoded_result[:len(vec_a)])]) / n
    if score < best_score:
        best_score = score
        best_index = index
print('Best Degree is ',context_list[best_index][1],'with error',best_score)

def getCombinations(N,M):
	allCombos = []
	for num in itertools.combinations(range(10), N):
	    if len(set(str(digit) for digit in num)) == M:
	        allCombos.append(list(num))
	return allCombos

import itertools
print(getCombinations(3,2))	#example usage
