import tenseal as ts
from sklearn.preprocessing import normalize
import numpy as np

# Initialize context and key generator
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
keys = ts.KeyGenerator(context)
public_key = keys.create_public_key()
secret_key = keys.secret_key()
encryptor = ts.Encryptor(context, public_key)
decryptor = ts.Decryptor(context, secret_key)
evaluator = ts.Evaluator(context)

def encrypt_vector(v):
    return [encryptor.encrypt(x) for x in v]

def decrypt_result(ct):
    return decryptor.decrypt(ct)

def dot_product(vec1, vec2):
    assert len(vec1) == len(vec2), "Vectors must be same length to compute dot product"
    
    # Encryption
    encrypted_vec1 = encrypt_vector(vec1)
    encrypted_vec2 = encrypt_vector(vec2)
  
    # Dot Product Computation
    result = evaluator.multiply_many(encrypted_vec1, encrypted_vec2) 
    result = sum(result)
      
    # Decryption
    decrypted_res = decrypt_result(result)
        
    return decrypted_res

if __name__=='__main__':
    vectorA = [-0.5,-0.3,0.6,0.4]
    vectorB = [0.7,0.5,-0.2,-0.8]
    print("Dot product: ",dot_product(vectorA, vectorB))
# """
# This script is used to generate random data points within a certain range. It can also plot these generated data points on a graph. The purpose of this script is mainly for testing purposes.
# """

# import matplotlib.pyplot as plt
# import random

# class RandomDataPoints():
# 	def __init__(self, numberOfPoints = 100, minRange = 0, maxRange = 100):
# 		self.numberOfPoints = numberOfPoints
# 		self.minRange = minRange
# 		self.maxRange = maxRange
		
# 	# Generate random numbers between given ranges
# 	def genRandomNumbers(self):
# 	    self.randomList = []
# 	    for i in range(int(self.numberOfPoints)):
# 	        self.n = random.randint(int(self.minRange), int(self.maxRange))
# 	        self.randomList.append(self.n)
# 	    return self.randomList
			
# 	# Plots the randomly generated list of numbers using MatplotLib
# 	def plotGraph(self):
# 		if not hasattr(self,'randomList') or self.randomList is None :
# 			print('Generate some random numbers first by calling genRandomNumbers method before trying to plot them.')
# 			return False
				
# 		plt.hist(self.randomList, bins = 'auto', alpha = 0.7, rwidth = 0.85)
# 		plt.grid(axis = 'y', alpha = 0.75)
# 		plt.xlabel('Value')
# 		plt.ylabel('Frequency')
# 		plt.title('Histogram of Random Numbers')
# 		plt.show()

# rdp = RandomDataPoints(1000, -100, 100)
# data = rdp.genRandomNumbers()
# rdp.plotGraph()

# '''
# To use this class, create an object of it passing parameters like below:
# - Number of Data Points
# - Minimum Range Value
# - Maximum Range Value
# Then call methods accordingly:
# - Call `genRandomNumbers` to get your random data point list.
# - Call `plotGraph` to visualise those data points.
# '''#!/usr/bin/env python

# import os
# import sys
# import argparse
# import subprocess

# parser = argparse.ArgumentParser(description='Run tests against a specific version of Python.')
# parser.add_argument('--python', dest='version', default=None, help='The version of Python to test against. Defaults to system\'s Python interpreter.')
# args = parser.parse_args()

# PYTHONPATH = args.version if args.version else sys.executable

# os.chdir(os.path.join(os.getcwd(), 'tests'))
# subprocess.check_call([PYTHONPATH, '-m', 'unittest'])
# sys.exit(0)#src/config.py
# import torch
# device = torch.device("cuda") if torch.cuda.is_available() else torch.device("cpu")

# #src/dataset.py
# import pandas as pd
# from PIL import Image
# from torchvision import transforms
# from torch.utils.data import Dataset

# class CustomDataset(