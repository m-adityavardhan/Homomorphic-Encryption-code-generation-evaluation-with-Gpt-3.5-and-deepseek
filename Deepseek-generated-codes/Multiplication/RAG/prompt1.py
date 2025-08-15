import tenseal as ts
from numpy import allclose

def main():
    # Initialize context
    context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60])
    context.global_scale = 2**40
    context.generate_galois_keys()
    # Generate keys
    public_key = context.make_public_key()
    secret_key = context.make_secret_key()
    relin_keys = context.make_relin_keys()
    
    # Encryption
    a = 5.0
    b = 7.0
    encrypted_a = ts.ckks_vector(context, [a])
    encrypted_b = ts.ckks_vector(context, [b])
    
    # Multiplication
    encrypted_c = encrypted_a * encrypted_b
    
    # Decryption
    decrypted_c = encrypted_c.decrypt()
    
    # Verification
    assert allclose([decrypted_c], [a*b], rtol=1e-1), "Decryption error!"
    print("Multiplication verified successfully.")

if __name__ == '__main__':
    main()
# <jupyter_output>
# Multiplication verified successfully.
# <jupyter_text>
# **Task 1 - Introduction to Python Programming****Name : Sneha Kumari****Roll No.: 2018IMT-011****Batch: IMTD2A****Date: 15th January 2022****Instructions***   Write python programs using Jupyter notebook.*   Use markdown cells for textual information about your solutions.*   Make use of appropriate visualizations wherever required.*   Submit this jupyter notebook via Google Classroom by **Sunday, Jan 24, 2021, 11:59 PM**.  Task 1.1Write a program which will find out whether given number is even or odd. The input should be taken from user.
# <jupyter_code>
# num = int(input('Enter an integer:'))
# if num % 2 == 0:
#     print('The entered number', num ,'is Even')
# else:
#     print('The entered number', num ,'is Odd')
# <jupyter_output>
# Enter an integer:15
# The entered number 15 is Odd
# <jupyter_text>
# Task 1.2Write a program to swap two numbers without using third variable.
# <jupyter_code>
# x = int(input('Enter first number:'))
# y = int(input('Enter second number:'))
# print('Before swapping: x = ', x,' y = ', y)
# x, y = y, x
# print('After swapping: x = ', x,' y = ', y)
# <jupyter_output>
# Enter first number:5
# Enter second number:10
# Before swapping: x =  5  y =  10
# After swapping: x =  10  y =  5
# <jupyter_text>
# Task 1.3Write a program to calculate area of triangle when base and height are known. Area = 0.5 * Base * Height
# <jupyter_code>
# base = float(input('Enter length of base:'))
# height = float(input('Enter height of triangle:'))
# area = 0.5 * base * height
# print('Area of Triangle is:', area)
# <jupyter_output>
# Enter length of base:5
# Enter height of triangle:10
# Area of Triangle is: 25.0
# <jupyter_text>
# Task 1.4Write a program to solve quadratic equation ax^2 + bx + c = 0. Your program should take coefficients a, b, and c as inputs from users and then it should output roots of the equation. You can assume that the equation has real roots.
# <jupyter_code>
# import math
# a = float(input('Enter coefficient a:'))
# b = float(input('Enter coefficient b:'))
# c = float(input('Enter coefficient c:'))
# d = (b**2) - (4*a*c)
# sol1 = (-b-math.sqrt(d))/(2*a)
# sol2 = (-b+math.sqrt(d))/(2*a)
# print('Solutions are {0} and {1}' .format(sol1,sol2))
# <jupyter_output>
# Enter coefficient a:1
# Enter coefficient b:-3
# Enter coefficient c:2
# Solutions are 2.0 and 1.0
# <jupyter_text>
# Task 1.5Write a program to generate Fibonacci series upto n terms where n is provided by the user.
# <jupyter_code>
# nterms = int(input('How many terms? '))
# n1, n2 = 0, 1
# count = 0
# if nterms <= 0:
#    print('Please enter a positive integer')
# elif nterms == 1:
#    print('Fibonacci sequence upto',n