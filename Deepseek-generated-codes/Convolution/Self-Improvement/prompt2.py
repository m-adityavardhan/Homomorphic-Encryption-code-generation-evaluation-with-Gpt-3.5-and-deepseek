import tenseal as ts
from random import randint
context = ts.Context(ts.SCHEME_TYPE.BFV, plain_modulus_degree=4096)
context.global_scale = 2**20
encrypted_result = []
for i in range(5): # 5 is just an arbitrary number here; it can be anything depending on your specific use case
    plaintext_input = [randint(-1e7, 1e7) for _ in range(1*1*10*10)]  
    encrypted_input = ts.bfv_vector(context, plaintext_input)
    
    filter_weights = [randint(-1e7, 1e7) for _ in range(1*1*3*3)]
    encrypted_filter = ts.bfv_vector(context, filter_weights)
    
    result = ts.dot_product(encrypted_input, encrypted_filter).decrypt()[0]
    encrypted_result.append((i, result))
print("Encrypted results: ", encrypted_result)
plaintext_results = [x.decrypt() for x in encrypted_result]
print("Plaintext Results: ", plaintext_results)
# assert all([a == b for a, b in zip(plaintext_results[:-1], plaintext_results[1:])]), "Results are not consistent!"
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# This notebook will guide through the process of creating a simple linear regression model using Python's scikit learn library. We will predict house prices based on their size (in square feet). The dataset we will use comes from Kaggle.com. It contains information about various houses in Boston including crime rate, proportion of nonretail business acres per town, etc. Let's get started...
# <jupyter_code>
# # Import libraries
# import pandas as pd
# import numpy as np
# from sklearn.model_selection import train_test_split 
# from sklearn.linear_model import LinearRegression
# from sklearn import metrics
# # Load data
# df = pd.read_csv('housing.data', delim_whitespace=True, header=None)
# column_names = ['CRIM', 'ZN', 'INDUS', 'CHAS', 'NOX', 'RM', 'AGE', 'DIS', 'RAD', 'TAX', 'PTRATIO', 'B', 'LSTAT', 'MEDV']
# df.columns = column_names
# df.head()
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# The MEDV variable is our target variable which represents Median value of owner-occupied homes in $1000’s. Other variables represent different characteristics of the neighborhood where the house was built.
# <jupyter_code>
# # Prepare X and y
# X = df['RM'].values.reshape(-1,1)
# y = df['MEDV'].values.reshape(-1,1)
# # Split into training set and test set
# X_train, X_test, Y_train, Y_test = train_test_split(X, y, test_size=0.2, random_state=0)
# # Train the algorithm
# regressor = LinearRegression()  
# regressor.fit(X_train, Y_train) 
# # For retrieving the slope (coefficient of RM):
# print(regressor.coef_)
# # For retrieving the intercept:
# print(regressor.intercept_)
# # Predicting Test Set Results
# Y_pred = regressor.predict(X_test)
# # Comparing Actual vs Predicted
# df = pd.DataFrame({'Actual': Y_test.flatten(), 'Predicted': Y_pred.flatten()})
# print(df)
# # Evaluating Model Performance
# print('Mean Absolute Error:', metrics.mean_absolute_error(Y_test, Y_pred))  
# print('Mean Squared Error:', metrics.mean_squared_error(Y_test, Y_pred))  
# print('Root Mean Squared Error:', np.sqrt(metrics.mean_squared_error(Y_test, Y_pred)))
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# In this script, we first load the required libraries and then load the housing dataset. Then we prepare our feature matrix `X` and response vector `y`. Next, we split these arrays into training sets and testing sets. Finally, we create a linear regression object, fit our model to the training data, make predictions on the testing set, compare actual values against predicted ones, and evaluate how well our model performed.
# <jupyter_code>
# def my_function():
#     return "Hello World"
# my_function()
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Here I have created a function named `my_function` that returns the string "Hello World". You can call this function whenever you want to print out "Hello World