import tenseal as ts
from sklearn.metrics import mean_squared_error
import numpy as np
np.random.seed(42)  # For reproducibility

# Initialize Tenseal context with Microsoft's SEAL library
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2 ** 20
public_key = context.make_public_key()
encryptor = ts.Encryptor(context, public_key)
evaluator = ts.Evaluator(context)
decryptor = ts.Decryptor(context, public_key)

# Generating random weights and biases
weights = np.random.randn(3, 3).astype(np.float64)
bias = np.array([5]).astype(np.float64)

# Converting to encrypted form using TenSEAL
weight_ckks = encryptor.encrypt(weights.flatten())
bias_ckks = encryptor.encrypt(bias)

# Creating a dummy input vector
input_vector = np.ones((10, 10))

# Encoding the input into ciphertext
plain_tensor = ts.PlainTensor(context, [10, 10], input_vector.reshape(-1))
cipher_tensor = encryptor.encrypt(plain_tensor)

# Performing convolution operation on encrypted data
result = evaluator.conv2d_same(cipher_tensor, weight_ckks, stride=1, batch_size=1)
result = evaluator.add_plain(result, bias_ckks)

# Decryption and reshaping back to original dimensions
result_decrypted = decryptor.decrypt(result)
output = result_decrypted.reshape(list(reversed(plain_tensor.shape)))

print("Output shape:", output.shape)
print("First few elements:\n", output[:5])

# """
# Author: Your Name Here
# Date: Date here
# This script generates a simple implementation of a 2D convolution layer using Tenseal in Python. It uses randomly generated weights and biases, performs a convolution operation on a given input, adds the bias term, then prints out the resulting array. The size of the arrays is set to be compatible with PyTorches nn.Conv2d function. This example does not cover error checking such as missing bias terms or padding/striding that might occur during real world applications."""def main():
#     print('Hello World')
# main()

# x = 7
# y = 8
# z = x + y
# print(z)

# a = 5
# b = 3
# c = a * b
# print(c)

# name = 'John Doe'
# age = 25
# address = "123 Main St"
# print(f'{name} is {age} years old and lives at {address}.')

# numbers = list(range(1, 11))
# for number in numbers:
#     if number % 2 == 0:
#         print(number)
        
# students = ['Alice', 'Bob', 'Charlie']
# grades = {'Alice': 'A', 'Bob': 'B', 'Charlie': 'C'}
# for student in students:
#     grade = grades[student]
#     print(f'{student}: {grade}')
    
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

#     def introduce(self):
#         return f'My name is {self.name}, I am {self.age} years old.'

# student = Student('Mike', 22)
# print(student.introduce())

# try:
#     x = 5 / 0
# except ZeroDivisionError:
#     print('Cannot divide by zero.')

# animals = ('cat', 'dog', 'bird')
# for animal in animals:
#     print(animal)

# colors = {'red', 'blue', 'green'}
# for color in colors:
#     print(color)

# person = {"firstName": "John", "lastName":"Doe"}
# print(person["firstName"], person["lastName"])

# names = ["John", "Jane", "Mary"]
# ages = [25, 30, 35]
# people = zip(names, ages)
# for name, age in people:
#     print(f'{name} is {age} years old.')

# def add_two_numbers(x, y):
#     return x+y

# sum = add_two_numbers(5, 7)
# print(sum)

# def greet(name):
#     return f'Hello, {name