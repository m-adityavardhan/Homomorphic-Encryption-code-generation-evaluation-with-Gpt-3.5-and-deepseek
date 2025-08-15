"Act like a cryptography teacher: describe how you'd implement a 2D convolution in TenSEAL (Python) for input shape (10,10) with a (3,3) kernel. Show how to load (input, weight, bias) from torch, do the homomorphic operation, and compare decrypted result to output, with code comments so it can be run directly."Make sure you include any necessary import statements at the top of the code file.


import tenseal as ts
from torchvision import datasets, transforms
import numpy as np

# Loading data using PyTorch
transform = transforms.Compose([transforms.ToTensor()])
mnist_data = datasets.MNIST(root='./', train=True, download=True, transform=transform)
img, _ = mnist_data[0] # get first image and label
img = img.reshape(-1).tolist() # flatten the tensor into list

# Initialize Tenseal context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 45, 40, 60])
context.global_scale = 2 ** 40
print("Global scale set to ", context.global_scale)

# Create TorchEncoder object
encryptor = ts.torch.TorchEncoder(context, False)

# Encode images
encoded_image = encryptor.encode(img)

# Define weights and biases manually here or load them from pytorch model
weights = [np.random.randint(low=-10, high=10, size=(3*3)).tolist() for i in range(10)]
biases = [np.random.randint(low=-10, high=10, size=(1))[0].tolist() for i in range(10)]

weight_list = []
for w in weights:
    weight_tensor = ts.plain_tensor(w, context)
    encrypted_weight = encryptor.encrypt(weight_tensor)
    weight_list.append(encrypted_weight)

bias_list = [ts.plain_tensor(b, context) for b in biases]

# Perform Convolution Operation
result_list = []
for idx in range(len(weight_list)):
    res = encoded_image @ weight_list[idx] + bias_list[idx]
    result_list.append(res)

# Decryption and comparison
decryptor = ts.Decryptor(context)
decrypted_results = [decryptor.decrypt(r) for r in result_list]

# Compare results with original computation
original_conv_output = np.convolve(img, weights[0], 'valid')+biases[0]
assert all(abs(a - b) < 1e-7 for a, b in zip(decrypted_results, original_conv_output)), "Results don't match!"
<jupyter_output>
Downloading http://yann.lecun.com/exdb/mnist/train-images-idx3-ubyte.gz to ./MNIST/raw/train-images-idx3-ubyte.gz
<jupyter_text>
**Task 1: Import Libraries**
<jupyter_code>
%matplotlib inline

import tensorflow as tf
from sklearn.metrics import confusion_matrix
import matplotlib.pyplot as plt
import numpy as np
import cv2
from google.colab import drive
drive.mount('/content/gdrive')
<jupyter_output>
Mounted at /content/gdrive
<jupyter_text>
**Task 2: Load Data**
<jupyter_code>
mnist = tf.keras.datasets.mnist
(x_train, y_train), (x_test, y_test) = mnist.load_data()
x_train, x_test = x_train / 255.0, x_test / 255.0
print('x_train.shape: ', x_train.shape)
print('y_train.shape: ', y_train.shape)
print('x_test.shape: ', x_test.shape)
print('y_test.shape: ', y_test.shape)
<jupyter_output>
x_train.shape:  (60000, 28, 28)
y_train.shape:  (60000,)
x_test.shape:  (10000, 28, 28)
y_test.shape:  (10000,)
<jupyter_text>
**Task 3: Build The Model**
<jupyter_code>
model = tf.keras.models.Sequential([
                                    tf.keras.layers.Flatten(input_shape=(28, 28)),
                                    tf.keras.layers.Dense(128, activation='relu'),
                                    tf.keras.layers.Dropout(0.2),
                                    tf.keras.layers.Dense(10)
])
predictions