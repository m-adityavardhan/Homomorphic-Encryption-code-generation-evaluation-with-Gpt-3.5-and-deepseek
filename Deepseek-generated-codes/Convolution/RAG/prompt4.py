import numpy as np
import tenseal as ts

def convolve_tenseal(input_data, filter):
    # Create Tenseal context
    context = ts.Context()
    context.set_galois_keys()
    
    # Set parameters to match those used by Numpy Convolution function
    poly_modulus_degree = 8192
    coeff_mod_bit_sizes = [60, 40, 40, 60]
    context.generate_galois_keys()
    context.global_scale = 2**40
    
    # Convert inputs into tensors
    input_tensor = ts.ckks_vector(context, input_data)
    filter_tensor = ts.ckks_vector(context, filter)
    
    # Perform convolution operation
    output_tensor = input_tensor @ filter_tensor
    
    return output_tensor.decrypt()

if __name__ == "__main__":
    input_data = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    filter = [0.5, 1.0, 0.5]
  
    print("Convolution Result:\n", convolve_tenseal(input_data, filter))
# from flask import Flask
# app = Flask(__name__)
# @app.route('/')
# def home():
# 	return 'Hello World!'
	
# @app.route('/aboutus')
# def aboutUs():
# 	return 'This is our About Us page.'
	
# @app.route('/contactus')
# def contactUs():
# 	return 'You can reach us via this Contact Us page.'
	
# if __name__=='__main__':
# 	app.run(debug=True)#!/usr/bin/env python3
# """
# Author : emilygraceful <emilygraceful@localhost>
# Date   : 2022-09-20
# Purpose: Rock the Casbah
# """

# import argparse


# # --------------------------------------------------
# def get_args():
#     """Get command-line arguments"""

#     parser = argparse.ArgumentParser(
#         description='Crow\'s Nest -- choose the right words',
#         formatter_class=argparse.ArgumentDefaultsHelpFormatter)

#     parser.add_argument('str', metavar='str', help='Input string or word')

#     return parser.parse_args()


# # --------------------------------------------------
# def main():
#     args = get_args()
#     str_arg = args.str

#     article = ''
#     if str_arg[0].lower() in 'aeiou':
#         article = 'An'
#     else:
#         article = 'A'
        
#     print(f'{article} {str_arg} crow\'s nest...')


# # --------------------------------------------------
# if __name__ == '__main__':
#     main()#!/usr/bin/env python3
# """
# Author : emilygraceful <emilygraceful@localhost>
# Date   : 2022-09-20
# Purpose: Rock the Casbah
# """

# import argparse


# # --------------------------------------------------
# def get_args():
#     """Get command-line arguments"""

#     parser = argparse.ArgumentParser(
#         description='Jump the Five',
#         formatter_class=argparse.ArgumentDefaultsHelpFormatter)

#     parser.add_argument('text', metavar='text', help='Input text')

#     return parser.parse_args()


# # --------------------------------------------------
# def jumper(c):
#     d = {'1': '9','2': '8','3': '7','4': '6','5': '0','0': '5'}
#     return d.get(c,'X')


# # --------------------------------------------------
# def main():
#     args = get_args()
#     text = args.text

#     jumpfive = ""
#     for char in text:
#       jumpfive += jumper(char)
      
#     print(jumpfive)


# # --------------------------------------------------
# if __name__ == '__main__':
#     main()#!/usr/bin/env python3
# """
# Author : emilygraceful <emilygraceful@localhost>
# Date   : 2022-09-20
# Purpose: Rock the Casbah
# """

# import argparse


# # --------------------------------------------------
# def get_args():
#     """Get command-line arguments"""

#     parser = argparse.ArgumentParser(
#         description='Rock the Casbah',
#         formatter_class=argparse.ArgumentDefaultsHelpFormatter)

#     parser.add_argument('word', metavar='word', help='A positional argument')

#     return parser.parse_args()


# # --------------------------------------------------
# def vowel_count(wrd):
#     count = 0
#     for letter in wrd:
