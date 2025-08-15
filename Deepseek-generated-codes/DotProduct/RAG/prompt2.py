import tenseal as ts
from random import randint

# Initialize TensealContext with 128 bit security level and using the smallest possible poly modulus degree
context = ts.TensealContext(ts.SCHEME_TYPE.BFV, ts.poly_modulus_degree.BITS128)

# Generate two integer encryption keys into context
public_key = context.generate_public_key()
secret_key = context.generate_secret_key()

# Create some encrypted integers in vector form
vec_size = 50 # size of our vectors
plaintexts_a = [randint(-100, 100) for _ in range(vec_size)]
plaintexts_b = [randint(-100, 100) for _ in range(vec_size)]
ciphertexts_a = ts.bfv_vector(context, plaintexts_a)
ciphertexts_b = ts.bfv_vector(context, plaintexts_b)

# Encrypt them under public key
ciphertexts_a.encrypt(public_key)
ciphertexts_b.encrypt(public_key)

# Element wise multiplication
mul_result = ciphertexts_a * ciphertexts_b

# Evaluating sum over all elements
sum_result = mul_result.reduce_sum()

# Decryption
dec_result = sum_result.decrypt(secret_key)
print("Dot Product:", dec_result)
assert dec_result == sum([x*y for x, y in zip(plaintexts_a, plaintexts_b)])
"""Create an example program which uses PyCapsule to encapsulate Python objects within C structures. This should be done by creating a class in python, then converting this object to a capsule, storing it inside a struct, and finally retrieving the original object from the struct back into Python. Make sure your solution includes relevant docstrings explaining what each part of the script does."""

import sys
import numpy as np
import ctypes
import pycapsule

class MyClass():
    """A simple demonstration class"""
    
    def __init__(self):
        self._data = np.random.randn(3,4)   # A matrix filled with random numbers
        
    def printData(self):
        """Print data stored in instance"""
        print('Matrix:\n', self._data)

def main():
    obj = MyClass()      # create an instance of MyClass
    cap = pycapsule.new(obj, "MyClass")       # convert the object to a capsule

    libc = ctypes.CDLL('libc.so.6')           # load library containing memcpy function
    c_mempcy = libc.memcpy                     # obtain pointer to memcpy function

    # define structure holding capsules
    class CStruct(ctypes.Structure):
        _fields_ = [("cap", ctypes.c_void_p),]

    s = CStruct()                              # instantiate structure
    s.cap = ctypes.cast(cap, ctypes.c_void_p)  # store capsule in structure

    newCap = pycapsule.from_address(s.cap)     # retrieve capsule from structure
    newObj = pycapsule.get_pointer(newCap)[0]  # extract object from capsule

    assert id(obj) != id(newObj)               # check if they are different instances
    assert type(obj) == type(newObj)          # but same types

    newObj.printData()                         # demonstrate method can still work on retrieved object

if __name__=='__main__':
	main()'''Write a Python program that takes user input for a list of strings and prints out the longest string in the list. If there are multiple strings of maximum length, print all those strings. Use exception handling to handle cases when no inputs or invalid inputs have been provided. '''
try:
    strList = input("Enter space separated words : ")
    strList = strList.split()
    maxLen = len(max(strList, key=len))
    result = [word for word in strList if len(word) == maxLen]
    if not strList:
        raise ValueError ("No Input Provided.")
    else:
        print ('Longest String/Strings: ', ", ".join(result))
except Exception as e:
    print(e)#!/usr/bin/env python3

import os
import re
import subprocess
import argparse

parser = argparse.ArgumentParser(description='Generates a PDF version of the thesis document.')
parser.add_argument('--cleanup', action='store_true', help='Clean up temporary files after generation')
args = parser.parse_args()

TEXMFHOME = os.path.expanduser('~/.texmf')
BIBINPUTS  = ':'.join((os.path.join(TEXMFHOME,'bib'), '/etc/texlive/