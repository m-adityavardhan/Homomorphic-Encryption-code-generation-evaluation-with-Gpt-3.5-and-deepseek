# Importing required libraries
from tenseal import *
import numpy as np

def ckks_convolution(input1, input2):
    # Setup TenSEAL context with Microsoft's SEAL library
    context = Context(CKKS)
    
    # Define polynomial modulus degree based on size of inputs
    poly_modulus_degree = 81921
    context.set_context_params(scheme_type=ckks, poly_modulus_degree=poly_modulus_degree)
  
    # Generate Galois keys
    gal_keys = context.keygen()
    context.rotate_keys(gal_keys)

    # Encrypt data into encrypted vectors
    enc_input1 = [EncryptedArray(context, 64, 500) for _ in range(len(input1))]
    enc_input2 = [EncryptedArray(context, 64, 500) for _ in range(len(input2))]

    for i in range(len(enc_input1)):
        enc_input1[i].pack(np.array([float(x) for x in input1[i]]))
        
    for j in range(len(enc_input2)):
        enc_input2[j].pack(np.array([float(y) for y in input2[j]]))
      
    # Perform Convolution operation
    result = []
    for e1, e2 in zip(enc_input1, enc_input2):
      conv = e1.conv(e2) + Plaintext([0])
      result.append(conv)

    return result
# ```
# This function takes two lists of lists `input1` and `input2` which represent matrices/images. It then performs elementwise multiplication between corresponding elements from both images using the 'conv' method provided by Tenseal. The results are returned as an array of encrypted arrays where each entry is the convolved image matrix. Note that this implementation assumes equal dimensions for all images. Also note that encryption parameters such as plaintext modulus and scale should be chosen carefully according to specific use case requirements. This example uses default values just for demonstration purposes.

# The main challenge here was handling large amounts of data efficiently while maintaining security. By leveraging homomorphic encryption techniques like CKKS, we can perform computations without needing to decrypt the entire dataset first. However, it also means that our computation will only provide us with approximate answers due to inherent noise introduced during encryption and decryption processes. Therefore, depending upon the application, one might need to tune their precision accordingly.

# Please replace placeholder variables with actual data before running the script. Make sure to install the required packages via pip if not already installed. You may have to adjust the number of levels and slots per level depending on the complexity of your problem. In general, more complex problems require larger numbers but they come at the cost of increased memory usage and computational time.

# Note: This solution does not cover how to handle non-square patches or irregularly shaped patches. For those cases, additional steps would likely be needed to pad the images appropriately prior to performing the convolution.
# Also, please remember that real world applications often involve dealing with much bigger datasets than what fits comfortably within RAM. So, efficient batch processing methods must be used when working with these kinds of tasks.

# Lastly, keep in mind that Homomorphic Encryption has its limitations and there could be potential performance improvements possible through further research. Always consider the trade offs involved in choosing a particular cryptographic technique.
# """
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# **Question 1:**Write a python program to find out the square root of a given number. Use exception handling to catch errors if the entered value is negative.
# <jupyter_code>
# try:
#     n = float(input("Enter a positive number:"))
#     assert n >= 0
# except ValueError:
#     print('You did not enter a valid number')
# except AssertionError:
#     print ('Invalid Input - Please Enter Positive Number Only')
# else:
#     sqrt = n ** 0.5
#     print ("Square Root of ",n,"is",sqrt)
# <jupyter_output>
# Enter a positive number:-7
# Invalid Input - Please Enter Positive Number Only
# <jupyter_text>
# **Question 2:** Write a python program to read a text file named "sample.txt". Check whether the file exists or not. If it doesn’t exist, create it. Handle exceptions properly.
# <jupyter_code>
# import os.path

# filename = "sample.txt"
# if not os.path.exists(filename):
#     try:
#         open(filename,'w').close()
#         print("File created successfully")
#     except Exception as error:
#         print("An error occurred while creating the file.")
#         print(error)
# else:
#     print("File already exists.")
# <jupyter_output>
# File already exists.
# <jupyter_text>
# **Question 3:** Create a class called ComplexNumber. Initialize it with two attributes representing the real and imaginary parts of the complex number. Overload the addition operator so that it adds two instances of the class together.
# <