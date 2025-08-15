# Import required libraries
from tenseal import *
import numpy as np

def ckks_convolution(input_data):
    # Setup Tenseal context
    context = Context(CKKSKind.CHEAP)
    context.global_scale = 2 ** 20
    
    # Create plaintext vectors
    pt1 = Plaintext(np.array([[1/9]*9]))   # Kernel weights
    pt2 = Plaintext(input_data)             # Input data

    # Encrypt them
    enc_pt1 = [context.encrypt(p) for p in pt1]
    enc_pt2 = context.encrypt(pt2)

    # Extract patches
    patches = []
    for i in range(len(input_data)):
        for j in range(len(input_data[i])):
            start_row = max(0, i-1)
            end_row = min(len(input_data), i+2)
            start_col = max(0, j-1)
            end_col = min(len(input_data[i]), j+2)
            patch = input_data[start_row:end_row, start_col:end_col].flatten()
            patches.append(patch)

    # Multiply and add
    results = []
    for patch, weight in zip(patches, enc_pt1):
        product = context.multiply_plain(weight, enc_pt2)
        result = context.sum(product).decrypt()
        results.append(result)
        
    return results

testcase_inputs = [[56, 48, 72], [18, 14, 10]]
print("Input Data : ", testcase_inputs)
output = ckks_convolution(testcase_inputs)
print("\nOutput after convolution operation : ")
for out in output:
    print('{:.2f}'.format(out))
