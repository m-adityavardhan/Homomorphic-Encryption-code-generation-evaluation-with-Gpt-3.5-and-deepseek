import tenseal as ts
from utils_ckks import *  # This is not part of Tenseal package but we assume this to be available for loading vectors etc.

# Initialize context object which will hold all parameters related to the encryption scheme
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Generate keys
public_key = context.make_public_key()
secret_key = context.make_secret_key()
encrypted_result = None

def add_vectors():
    global encrypted_result
    
    # Loading vector 'a' and 'b' from python test cases
    vec_a = get_vector('a')   # Assuming there exists function `get_vector` that loads data from your tests
    vec_b = get_vector('b')   # Same here

    # Encryption
    seq_a = ts.plain_to_ckks(context, vec_a)
    seq_b = ts.plain_to_ckks(context, vec_b)

    enc_a = ts.Encryptor(context, public_key)(seq_a)
    enc_b = ts.Encryptor(context, public_key)(seq_b)

    # Addition
    encrypted_sum = ts.Evaluator(context)([enc_a, enc_b], sum_square_poly)

    # Decryption
    dec_res = ts.Decryptor(context, secret_key)(encrypted_sum)
    res = ts.ckks_to_plain(dec_res)

    # Verification
    assert np.allclose(vec_a + vec_b, res), "Verification failed!"

add_vectors()

import sys
import random

try:
    if len(sys.argv) == 3:
        low, high = int(sys.argv[1]), int(sys.argv[2])
except ValueError:
    print("Invalid Input")
    exit(-1)
except IndexError:
    print("No value specified.")
    low, high = 1, 50

randomNumber = random.randint(low,high)
print ("Random Number generated : ", randomNumber )#!/usr/bin/env python

'''
Created on Oct 7, 2017

@author: jonathan
'''

class Solution(object):
	def reverseString(self, s):
		return s[::-1]
		
if __name__ == '__main__':
	s = Solution();
	assert(s.reverseString("hello")=="olleh"), "Test case 1 Failed"
	assert(s.reverseString("Hannah")=="hannaH"), "Test case 2 Failed"
	print("All Test Cases Passed")# -*- coding: utf-8 -*-
"""
Created on Mon Mar 16 14:09:09 2020

@author: User
"""

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

dataset = pd.read_csv('Churn_Modelling.csv')
X = dataset.iloc[:, 3:-1].values
y = dataset.iloc[:,-1].values

#Encoding categorical data
from sklearn.preprocessing import LabelEncoder, OneHotEncoder
labelencoder_X_1 = LabelEncoder()
X[:, 1] = labelencoder_X_1.fit_transform(X[:, 1])
labelencoder_X_2 = LabelEncoder()
X[:, 2] = labelencoder_X_2.fit_transform(X[:, 2])
onehotencoder = OneHotEncoder(categorical_features = [1])
X = onehotencoder.fit_transform(X).toarray()
X = X[:, 1:]

#Splitting into training & testing sets
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size= 0.2 , random_state= 0)

#Feature Scaling
from sklearn.preprocessing import StandardScaler
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

#Building ANN
import keras
from keras.