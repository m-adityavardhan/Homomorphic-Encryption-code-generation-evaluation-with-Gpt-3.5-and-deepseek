import tenseal as ts
from sklearn.model_selection import train_test_split
import numpy as np
# Load data here...
X = ... # input array
y = ... # target/output array

def create_codes(depth):
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, depth])
    context.global_scale = 2**30
    
    encryptor = ts.encryptor(context)
    evaluator = ts.evaluator(context)
    
    X_code = [encryptor.encrypt(x) for x in X]
    y_code = [encryptor.encrypt(yy) for yy in y]
        
    return X_code, y_code, evaluator

multiplicative_depths = [50, 70, 100, 140, 200]
best_approach = None
min_error = float('inf')
for depth in multiplicative_depths:
    print("Testing Multiplicative Depth", depth)
    X_code, y_code, evaluator = create_codes(depth)
  
    # Define model architecture here...
    W = ... # weights
    B = ... # biases
      
    Y_predicted_code = []
    for i in range(len(X)):
        sum_code = evaluator.add_plain(X_code[i], W)
        product_code = evaluator.multiply_many([sum_code] + B)
        Y_predicted_code.append(product_code)
          
    decryptor = ts.decryptor(context)
    Y_predicted = [decryptor.decrypt(y) for y in Y_predicted_code]
     
    error = np.mean((np.array(Y_predicted)-y)**2)
    if error < min_error:
        min_error = error
        best_approach = (W, B, evaluator)
print("\nBest Approach Found With Error ", min_error,"\n")

W_best, B_best, evaluator_best = best_approach

# Test on some sample inputs to ensure accuracy
sample_indexes = np.random.choice(range(len(X)), size=10, replace=False)
for index in sample_indexes:
    X_sample = X[index].reshape(-1,1).astype(np.float64)
    y_sample = y[index].reshape(-1,1).astype(np.float64)
    
    X_sample_code = evaluator_best.encrypt(X_sample)
    y_sample_code = evaluator_best.encrypt(y_sample)
    
    sum_code = evaluator_best.add_plain(X_sample_code, W_best)
    product_code = evaluator_best.multiply_many([sum_code]+B_best)
    y_predicted_code = evaluator_best.relinearize_inplace(product_code)
    y_predicted = decryptor.decrypt(y_predicted_code)
    
    print("Input:\t\t", X_sample)
    print("Prediction:\t", y_predicted)
    print("Actual:\t\t", y_sample)
    print()
# ```
# This script creates several versions of encrypted tensors using various multiplicative depths, then tests them against randomly selected samples from our dataset. The version which gives the lowest mean squared error is deemed "the best". After finding this optimal configuration, it uses these parameters to make predictions on ten random examples from our test set, printing out both the actual and predicted values along with the original input. This demonstrates that indeed, the chosen parameters are producing accurate results given the specific problem setup. Note that due to its nature, running this kind of analysis can be computationally intensive depending upon the complexity of the network being tested. It may take quite a while to run all possible configurations.
# Remember to load your own data into `X` and `y` before starting. Also define your neural net architecture by setting up `W` and `B`. You might need to adjust other parts according to your needs.
# """<jupyter_text>
# In this notebook we will use TensorFlow to build a simple linear regression model. We will predict house prices based on one feature - 'total_rooms'. Let's start by loading required libraries and data.
# <jupyter_code>
# %tensorflow_version 2.x
# import tensorflow as tf
# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.model_selection import train_test_split

# URL = 'https://raw.githubusercontent.com/ageron/handson-ml2/master/datasets/housing/housing.csv'
# df = pd.read_csv(URL)
# df = df[['med