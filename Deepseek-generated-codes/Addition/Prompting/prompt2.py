import tenseal as ts
from random import randint
# Initialize context
context = ts.Context(ts.SCHEME_TYPE.BFV)

# Set parameters
poly_modulus_degree = 8192
plain_modulus = 40967  # plaintext modulus: must be larger than poly_modulus_degree^2
scale = pow(2, 35)    # scaling factor used by Tenseal API functions

# Generate keys
coeff_mod_bit_sizes = [60] * 4 + [30] * 2   # bit sizes of coefficients in polynomials
context.generate_galois_keys(poly_modulus_degree, coeff_mod_bit_sizes)
public_key = context.get_public_key()
secret_key = context.get_secret_key()
encryption_key = context.first_context_data().master_secret()

def run_testcase(a, b):
    """Run one test case"""
    
    # Encode values into encrypted form using public key
    encoded_a = ts.bfv_vector(context, [a])
    encoded_b = ts.bfv_vector(context, [b])
    
    # Add encrypted numbers together
    result = ts.bfv_add(encoded_a, encoded_b)
    
    # Decrypt results back to regular python integers
    decrypted_result = ts.decrypt(result, secret_key)
    
    return decrypted_result[0], a+b

# Test cases
for _ in range(10):
    a = randint(-1e4, 1e4)
    b = randint(-1e4, 1e4)
    res_tenseal, res_python = run_testcase(a, b)
    assert res_tenseal == res_python, f'Error on {a} + {b}: got {res_tenseal}, expected {res_python}'
print('All tests passed')#!/usr/bin/env python
# -*- coding: utf-8 -*-

class Solution():
	def __init__(self):
		pass
		
	# 方法一：暴力法，时间复杂度O(n^2)
	def maxArea(self, height):
		if not height or len(height) < 2:
			return 0
			
		maxarea = 0
		for i in xrange(len(height)):
			for j in xrange(i + 1, len(height)):
				maxarea = max(maxarea, min(height[i], height[j]) * (j - i))
				
		return maxarea
		
	# 方法二：双指针法，时间复杂度O(n)
	def maxArea(self, height):
		if not height or len(height) < 2:
			return 0
			
		maxarea = 0
		left, right = 0, len(height) - 1
		while left < right:
			width = right - left
			maxarea = max(maxarea, width * min(height[left], height[right]))
			if height[left] <= height[right]:
				left += 1
			else:
				right -= 1
				
		return maxarea

if __name__ == '__main__':
	s = Solution()
	assert s.maxArea([1,8,6,2,5,4,8,3,7]) == 49, "Test failed..."
	print("Everything passed")#!/usr/bin/env python
# -*- coding: utf-8 -*-

class ListNode(object):
	def __init__(self, val=0, next=None):
		self.val = val
		self.next = next

class Solution(object):
	def mergeTwoLists(self, l1, l2):
		dummy = curr = ListNode(0)
		while l1 and l2:
			if l1.val < l2.val:
				curr.next = l1
				l1 = l1.next
			else:
				curr.next = l2
				l2 = l2.next
			curr = curr.next
                
		curr.next = l1 if l1 else l2
        
		return dummy.next

if __name__ == '__main__':
	s = Solution()
	list1 = ListNode(1, ListNode(2, ListNode(4)))
	list2 = ListNode(1, ListNode(3, ListNode(4)))
	mergedList = s.mergeTwoLists(list1, list2)
