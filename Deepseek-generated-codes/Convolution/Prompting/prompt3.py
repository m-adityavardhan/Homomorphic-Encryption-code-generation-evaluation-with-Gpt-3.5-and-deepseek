# Importing required libraries
from tenseal import *
import numpy as np

def ckks_conv(input_data, filter):
    # Setup Tenseal context with parameters defining the level of homomorphic encryption and the scale of the data
    context = Context(CKKSContextParams(scheme_type=SchemeType.CKKS, poly_modulus_degree=4096))
    
    # Enable automatic relinISation
    context.global_scale = 2 ** 27
    context.generate_galois_keys()

    # Create plaintext vectors from our inputs
    ptxt_i = Plaintext(context)
    ptxt_f = Plaintext(context)

    # Encrypt the inputs into ciphertexts using the public key
    ciph_i = [context.encrypt(ptxt_i.pack(x)) for x in input_data]
    ciph_f = [context.encrypt(ptxt_f.pack(x)) for x in filter]

    # Perform convolution operation by iterating over each element in the input matrix
    result = []
    for i in range(len(ciph_i)-2):
        temp = []
        for j in range(len(ciph_i[0])-2):
            val = sum([sum([ciph_i[m][n].decrypt()*ciph_f[i-m+2][j-n+2] for n in range(3)]) for m in range(3)])
            temp.append(val)
        result.append(temp)
        
    return result
# """
# <!-- Global site tag (gtag.js) - Google Analytics -->
# <script async src="https://www.googletagmanager.com/gtag/js?id=G-XL44S2GJJ7"></script>
# <script>
#   window.dataLayer = window.dataLayer || [];
#   function gtag(){dataLayer.push(arguments);}
#   gtag('js', new Date());

#   gtag('config', 'G-XL44S2GJJ7');
# </script>
# """# A simple way to build a Convolutional Neural Network (CNN) model using PyTorch

# In this tutorial, we will walk through creating a basic CNN model using PyTorch. We will train the model on MNIST dataset, a commonly used dataset for beginners in machine learning. After training, we will evaluate the performance of the trained model.

# ## Prerequisites
# Before starting, please make sure you have installed the following packages:

# - Pytorch
# - Torchvision
# - Matplotlib
  
# You can install them via pip:

# ```bash
# pip install pytorch torchvision matplotlib
# ```

# ## Step 1: Load Dataset & Data Transformation
# Firstly, let's load the MNIST dataset provided by torchvision package. Then, we transform the images into tensor type and normalize them.

# ```python
# import torch
# from torchvision import datasets, transforms

# trainset = datasets.MNIST('~/.pytorch/MNIST_data/', download=True, train=True, transform=transforms.Compose([transforms.ToTensor(),transforms.Normalize((0.5), (0.5))]))
# testset = datasets.MNIST('~/.pytorch/MNIST_data/', download=True, train=False, transform=transforms.Compose([transforms.ToTensor(),transforms.Normalize((0.5), (0.5))]))
# trainloader = torch.utils.data.DataLoader(trainset, batch_size=64, shuffle=True)
# testloader = torch.utils.data.DataLoader(testset, batch_size=64, shuffle=True)
# ```

# ## Step 2: Define Model Architecture
# Next step is to define the