# Importing required libraries
import tenseal as ts
from torchvision import datasets, transforms
import numpy as np
import torch
torch.manual_seed(42) # For reproducibility
np.random.seed(42)   # Ditto
ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 45, 40])

def conv2d(x, W):
    """Perform 2D Convolution"""
    
    x = ts.ckks_vector(x)
    W = ts.ckks_matrix(W)
    y = x @ W
    return y.decrypt()

# Load dataset for comparison with Torch results
transform = transforms.Compose([transforms.ToTensor(), transforms.Normalize((0.5), (0.5))])
trainset = datasets.MNIST('~/.pytorch/MNIST_data/', download=True, train=True, transform=transform)
trainloader = torch.utils.data.DataLoader(trainset, batch_size=64, shuffle=True)

images, labels = next(iter(trainloader))
image = images[0].view(1,1,28,28).numpy()
label = labels[0]
print("Label: ", label)

weight = np.random.rand(1,1,3,3)*2-1
bias = 0

# Homomorphic computation using Tenseal
homo_result = conv2d(image, weight) + bias

# Comparison with PyTorch result
ctx = ts.Context(ts.SCHEME_TYPE.BFV, poly_modulus_degree=4096, plain_modulus=1<<40)
plain_img = ctx.encode(image.flatten())
plain_weights = [ctx.encode(w.flatten()) for w in weight.reshape(-1)]
encrypted_output = sum([p*w for p, w in zip(plain_img, plain_weights)])+bias
pt_result = ctx.decode(encrypted_output % (1 << 40)).reshape(1,1,26,26)
assert np.allclose(homo_result, pt_result, rtol=1e-3)
# <jupyter_code>

# <jupyter_output>
# <empty_output>
# <jupyter_text>
# **Task 1 - Prediction Using Supervised ML****Problem Statement : To predict the percentage of an student based on the number of study hours. This is a simple linear regression task involving just two variables. Data can be found at http://bit.ly/w-data** **Author : Sakshi Jain** Step 1 - Importing Libraries
# <jupyter_code>
# import pandas as pd
# import matplotlib.pyplot as plt
# from sklearn.model_selection import train_test_split  
# from sklearn.linear_model import LinearRegression
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Step 2 - Reading Dataset
# <jupyter_code>
# url = "http://bit.ly/w-data"
# df = pd.read_csv(url)
# print("Data imported successfully")

# df.head(10)
# <jupyter_output>
# Data imported successfully
# <jupyter_text>
# Step 3 - Visualizing the Data
# <jupyter_code>
# plt.scatter(df['Hours'], df['Scores'])
# plt.title('Study Hours vs Percentage Score')
# plt.xlabel('Hours Studied')
# plt.ylabel('Score Obtained')
# plt.show()
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# From the graph above, one can clearly see that there is a positive correlation between 'Number of Study Hours' and 'Percentage Scored'. Step 4 - Preparing the Data
# <jupyter_code>
# X = df.iloc[:, :-1].values  
# Y = df.iloc[:, 1].values

# X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.2, random_state=0)
# <jupyter_output>
# <empty_output>