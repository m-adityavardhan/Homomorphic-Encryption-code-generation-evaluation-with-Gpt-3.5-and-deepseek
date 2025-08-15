import tenseal as ts
from random import randint

# Initialize context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2 ** 30
print("Global scale: ", context.global_scale)

# Generate two vectors 'a', 'b'. Here we are assuming they have same length n
n = 5   # Length of our vectors
a = [randint(-10, 10) for _ in range(n)]
b = [randint(-10, 10) for _ in range(n)]

# Create Tensor objects from lists
tensor_a = ts.ckks_vector(context, a)
tensor_b = ts.ckks_vector(context, b)

# Compute their dot product using matmul function
c = tensor_a @ tensor_b

# Verify result by computing it manually
manual_result = 0
for i in range(n):
    manual_result += a[i] * b[i]
    
assert abs((c - manual_result).as_plain() - 0) < 1e-6

# """In this script, we first initialize a CKKS Context object which is used to manage all operations on encrypted data. We then generate two integer vectors 'a' and 'b' each having five elements between -10 and 10. These can be replaced with your actual input vectors. The tensors representing these vectors are created using the `ckks_vector` method provided by Tenseal. Finally, we compute the dot product of these vectors using the `@` operator and verify its correctness against a naive implementation."""
# <jupyter_output>
# Global scale:  1073741824
# <jupyter_text>
# **Task 1: Importing Libraries & Load Data**
# <jupyter_code>
# import pandas as pd
# import numpy as np
# import seaborn as sns
# import matplotlib.pyplot as plt
# %matplotlib inline
# plt.style.use('ggplot')

# df = pd.read_csv('/content/drive/MyDrive/Colab Notebooks/Data Science Projects/Project 1 - House Prices:/train.csv')
# test_data = pd.read_csv("/content/drive/MyDrive/Colab Notebooks/Data Science Projects/Project 1 - House Prices:/test.csv")
# submission = pd.read_csv("/content/drive/MyDrive/Colab Notebooks/Data Science Projects/Project 1 - House Prices:/sample_submission.csv")

# display(df.head())
# display(test_data.head())
# display(submission.head())
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# **Task 2: EDA**
# <jupyter_code>
# total = df.isnull().sum().sort_values(ascending = False)
# percentage = (df.isnull().sum()/df.isnull().count()).sort_values(ascending = False)*100
# missing_data  = pd.concat([total, percentage], axis=1, keys=['Total', 'Percentage'])
# print(missing_data)
# df = df.dropna(axis=1)
# test_data = test_data.drop(['Alley','FireplaceQu','PoolQC','Fence'], axis=1)

# for col in ['MiscFeature']:
#     df[col].replace({np.nan:'None'},inplace=True)
#     test_data[col].replace({np.nan:'None'},inplace=True)

# for col in ['LotFrontage']:
#     df[col].fillna(df[col].mean(), inplace=True)
#     test_data[col].fillna(test_data[col].mean(), inplace=True)

# for col in ['BsmtQual','BsmtCond','BsmtExposure','BsmtFinType1','BsmtFinType2']:
#     df[col].replace({np.nan:'None'},inplace=True)
#     test_data[col].replace({np.nan:'None'},inplace=True)

# for col in ['GarageType','GarageYrBlt','GarageFinish','GarageQual','GarageCond']:
#     df[col].replace({np.nan:'None'},inplace=True)
#     test_data[col].replace({np.nan:'None'},inplace=True)

# for col in ['MSZoning','Utilities','Functional','Electrical','KitchenQual','SaleType','SaleCondition']:
#     df[col].replace({np.nan:'None'},inplace=True)
#     test_data[col].replace({np.nan:'None'},inplace=True)

