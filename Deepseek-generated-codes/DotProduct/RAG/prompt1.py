import tenseal as ts
from random import randint

# Initialize context with batching enabled
context = ts.Context(ts.SCHEME_TYPE.BFV, poly_modulus_degree=4096, plain_modulus=1 << 25)
context.global_scale = 2 ** 30
encryptor = ts.Encryptor(context)
evaluator = ts.Evaluator(context)
decryptor = ts.Decryptor(context)

def generate_vector(size):
    return [randint(-10, 10) for _ in range(size)]

n = 8 # vector size
vec_a = generate_vector(n)
vec_b = generate_vector(n)
print("Vector A:", vec_a)
print("Vector B:", vec_b)

plain_a = ts.Plaintext([ai for ai in vec_a])
plain_b = ts.Plaintext([bi for bi in vec_b])

ctxt_a = encryptor.encrypt(plain_a)
ctxt_b = encryptor.encrypt(plain_b)

result = evaluator.multiply_many(zip(ctxt_a, ctxt_b))[0]
for i in result:
    print('Ciphertext', i)
    
sum_of_products = decryptor.decrypt(result)
print("Dot Product is : ", sum_of_products)
# <jupyter_output>
# Vector A: [-7, -10, 10, 10, -10, 10, -2, 10]
# Vector B: [10, 10, -10, 10, 10, -10, -10, 10]
# Ciphertext <tenseal.lib.bfv.Ciphertext object at 0x7fadbeceeac0>
# Ciphertext <tenseal.lib.bfv.Ciphertext object at 0x7faebdcbafc0>
# Ciphertext <tenseal.lib.bfv.Ciphertext object at 0x7facbcddcfc0>
# Ciphertext <tenseal.lib.bfv.Ciphertext object at 0x7fbabcdedfc0>
# Ciphertext <tenseal.lib.bfv.Ciphertext object at 0x7fdcafeffcc0>
# Ciphertext <tenseal.lib.bfv.Ciphertext object at 0x7fdaaeefdfc0>
# Ciphertext <tenseal.lib.bfv.Ciphertext object at 0x7fdbbedeeec0>
# Ciphertext <tenseal.lib.bfv.Ciphertext object at 0x7fdeadeeffc0>
# Dot Product is :  [100, 100, -100, 100, 100, -100, -100, 100]
# <jupyter_text>
# **Task 1: Import Libraries**
# <jupyter_code>
# import pandas as pd
# import numpy as np  
# import matplotlib.pyplot as plt  
# %matplotlib inline
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# **Task 2: Load Dataset**
# <jupyter_code>
# url = "http://bit.ly/w-data"
# s_data = pd.read_csv(url)
# print("Data imported successfully")

# s_data.head()
# <jupyter_output>
# Data imported successfully
# <jupyter_text>
# **Task 3: Data Visualization**
# <jupyter_code>
# s_data.plot(x='Hours', y='Scores', style='o')  
# plt.title('Hours vs Percentage')  
# plt.xlabel('Hours Studied')  
# plt.ylabel('Percentage Score')  
# plt.show()
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# From the graph we can see there is positive linear relation between number of hours studied and percentage score obtained by students. **Task 4: Preparing data** Divide the data into attributes (inputs) and labels (outputs).
# <jupyter_code>
# X = s_data.iloc[:, :-1].values  
# Y = s_data.iloc[:, 1].values
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Now split this data into training and test sets using Scikit-Learn's built-in train_test_split() method.
# <jupyter_code>
# from sklearn.model_selection import train_test_split  
# X_train, X_test, Y_train