import tenseal as ts # Import Tenseal library

def main():
    context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])  
    
    # The parameters chosen here are:
    # - Scheme Type is CKKS which stands for Homomorphic Encryption with Conjugate Key-Switching. It allows computations on encrypted data without needing to decrypt it first.
    # - Poly_Modulus_Degree determines the size of the polynomials used by the scheme. A larger value provides more security but also requires more memory and processing power. Here we chose 8192 because it's large enough to provide good security while keeping reasonable performance.
    # - Coef_Mod_Bit_Sizes determine the bit sizes of the coefficients modulo polynomial. We have four values here, each corresponding to one coefficient in our encryption. These should be chosen based on your specific application requirements. In this case, we choose them arbitrarily.
        
    vecA = [1.0, 2.0, 3.0, 4.0]
    vecB = [5.0, 6.0, 7.0, 8.0]
      
    # Create an encrypted vector from the plaintext vectors using the context created earlier
    encVecA = ts.ckks_vector(context, vecA)
    encVecB = ts.ckks_vector(context, vecB)
     
    # Multiply the two encrypted vectors together
    resEncVec = encVecA @ encVecB
       
    # Decrypt the resulting encrypted vector back into a regular python list
    resDecVec = resEncVec.decrypt()
         
    print("The Resultant Vector after Multiplication : ",resDecVec)
          
if __name__ == "__main__":
    main()
# """
# This script will generate a random number between 1 and 100 inclusive. Then ask user to guess what the number is. If the guessed number is higher than actual number then display 'Too high', if lower then say 'too low'. Continue asking until correct answer is given. At last show how many attempts were made before getting the right answer.
# """

# import random
# attempt = 0
# number_to_guess = random.randint(1, 100)
# while True:
#     attempt += 1
#     try:
#         user_input = int(input('Guess a number between 1 and 100:'))
#         if user_input > number_to_guess:
#             print('Too High')
#         elif user_input < number_to_guess:
#             print('Too Low')
#         else:
#             break
#     except ValueError:
#         print('Invalid input, please enter integer only')
# print('Congratulations!! You found the number in {} tries.'.format(attempt))#!/usr/bin/env python

# '''
# Created on Oct 24, 2017

# @author: jonathan
# '''

# class Solution(object):
# 	def reverseString(self, s):
# 		return s[::-1]
		
# soln = Solution()
# assert soln.reverseString("hello")=="olleh", "Test Case Failed!"
# assert soln.reverseString("Hannah")=="hannaH", "Test Case Failed!"
# assert soln.reverseString("Jonathan")=="nahtonaJ", "Test Case Failed!"
# assert soln.reverseString("racecar")=="racecar", "Test Case Failed!"
# assert soln.reverseString("python")=="nohtyp", "Test Case Failed!"
# print ("All Test Cases Passed.")

# # Time Complexity: O(N), where N is length of string
# # Space Complexity: O(N), since slicing operation creates new copy of reversed string.
# # This solution uses Python built-in slice syntax to reverse the string. Slice operations take linear time so overall complexity is linear. Also space required would be proportional to the size of the string. So again, space complexity is linear.
# # Note: There exists other solutions like iterative method or recursive methods which can achieve same thing in different ways. But they might not use extra space as much as this solution does.
# # For example, Iterative way takes constant space i.e., O(1) whereas Recursive way has stack space equal to depth of recursion call i.e., O(N). Hence, depending upon problem constraints, some may perform better than others.
# # However, generally speaking, this solution is considered efficient due to its simplicity and readability.
# # And most importantly, it demonstrates understanding of Python language features such as String slicing.
# # Please note that these complexities assume worst case scenarios. Actual running times could vary slightly under various conditions.
# # Also, there exist multiple valid answers within acceptable limits of efficiency. Different approaches may yield different results when run on identical