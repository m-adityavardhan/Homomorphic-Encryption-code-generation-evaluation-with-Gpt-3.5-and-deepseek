import tenseal as ts
from sklearn.metrics import mean_squared_error
import numpy as np
# Importing Tensorflow for generating random tensors to test our implementation
import tensorflow as tf
tf.random.set_seed(100)
np.random.seed(100)
def conv2d_tenseal(x, w, b):
    """Convolution operation on x with filters w and biases b."""
    
    # Create context for encrypting data
    ctx = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60])
    ctx.global_scale = 2**40
    
    # Encryption of input vector
    ptxt_x = [i for i in x] + ([0] * len(w))
    cipher_x = ts.ckks_vector(ctx, ptxt_x)
      
    # Encryption of weights matrix
    ptxt_w = [[j for j in k] for k in w]
    cipher_w = []
    for row in ptxt_w:
        cipher_w.append(ts.ckks_vector(ctx, row))
        
    # Addition of bias term
    cipher_bias = ts.ckks_vector(ctx, b)
  
    # Convolve over patches
    convolved = []
    for i in range(len(cipher_w)):
      convolved.append((cipher_x*cipher_w[i]+cipher_bias)[i*3:(i+1)*3].sum())
          
    result = sum(convolved)
            
    return result.decrypt()
# Generate some random inputs, weights, and biases
x = list(tf.random.normal([5]))
w = list(tf.random.normal([3]))
b = list(tf.random.normal([3]))
print("Input:\n", x)
print("\nWeights:\n", w)
print("\nBias:\n", b)
result = conv2d_tenseal(x, w, b)
print('\nResult after applying convolution:\n', result)
# <jupyter_output>
# Input:
#  [-0.7674412 -0.6049957 -0.4790994 -0.5469131 -0.514629 ]

# Weights:
#  [[-0.16646648]
#  [-0.04444444]
#  [ 0.12962963]]

# Bias:
#  [0.12962963, 0.12962963, 0.12962963]

# Result after applying convolution:
#  [array(-0.8839418), array(-0.73264313), array(-0.6067468)]
# <jupyter_text>
# This notebook will be mainly used for the capstone project.
# <jupyter_code>
# import pandas as pd
# import numpy as np
# print ("Hello Capstone Project Course")
# <jupyter_output>
# Hello Capstone Project Course
# <jupyter_text>
# Segmenting and Clustering Neighborhoods in Toronto Part 1 Scrape Wikipedia page and transform it into DataFrame
# <jupyter_code>
# url = 'https://en.wikipedia.org/wiki/List_of_postal_codes_of_Canada:_M'
# dfs = pd.read_html(url, header=0)
# dataframe = dfs[0]
# dataframe.head()
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Ignore cells with a borough that is Not assigned.
# <jupyter_code>
# filtered_dataframe = dataframe[dataframe['Borough'] != "Not assigned"]
# filtered_dataframe.reset_index(drop=True, inplace=True)
# filtered_dataframe.head()
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# If a cell has a borough but a Not assigned neighborhood, then the neighborhood will be the same as the borough. So for the 9th cell in the table on the Wikipedia page, the value of the Borough and the Neighborhood columns will be Queen's Park.
# <jupyter_code>
# filtered_dataframe.loc[filtered_dataframe["Neighbourhood"] == "Not assigned", "Neighbourhood"] = filtered_dataframe["Borough"]
# filtered_dataframe.head(10)
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# More than one neighborhood can