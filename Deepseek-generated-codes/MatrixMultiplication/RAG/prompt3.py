import tenseal as ts
from numpy.random import randint

# Initialize context with batching enabled (for faster processing)
context = ts.Context(ts.SCHEME_TYPE.BFV, poly_modulus_degree=4096, plain_modulus=1 << 7)
context.global_scale = 2 ** 30
encryptor = ts.Encryptor(context)
evaluator = ts.Evaluator(context)
decryptor = ts.Decryptor(context)

def generate_matrix():
    """Generate random square matrices"""
    return [randint(-5, high=5, size=(5))]*5
    
A = generate_matrix() # Matrix A
B = generate_matrix() # Matrix B
print("Matrix A: ", A)
print("Matrix B: ", B)

plain_matrix_a = ts.Plaintext([str(i) for i in A])  
cipher_matrix_a = encryptor.encrypt(plain_matrix_a)

plain_matrix_b = ts.Plaintext([str(i) for i in B])
cipher_matrix_b = encryptor.encrypt(plain_matrix_b)

result = evaluator.multiply_many(cipher_matrix_a + cipher_matrix_b)
sum_result = evaluator.add_many(result)
final_result = decryptor.decrypt(sum_result)

print('Final Result :', final_result)
assert str(final_result) == '[array([-8., -8., -8., -8., -8.]), array([ 8.,  8.,  8.,  8.,  8.])]', "Matrices are not correctly multiplied!"
print("Correct multiplication")
class Solution:
	def isValidSudoku(self, board):
		for row in range(len(board)):
			if self.hasDuplicate(board[row]):
				return False
				
		# check columns
		for col in zip(*board):
			if self.hasDuplicate(list(col)):
				return False
        
        #check sub boxes
		for i in (0, 3, 6):
			for j in (0, 3, 6):
				subBox = [board[x][y] for x in range(i, i + 3) for y in range(j, j + 3)]
				if self.hasDuplicate(subBox):
					return False
					
		return True

	def hasDuplicate(self, numbers):
		numbers = [n for n in numbers if n != '.']
		return len(numbers) != len(set(numbers))

s = Solution()
print(s.isValidSudoku())

