# Importing required libraries 
from tenseal import *
import numpy as np

# Setting up SEALContext
context = SEALContext(scheme_type.CKKS)
poly_modulus_degree = 8192
coeff_mod_bit_sizes = [60, 40, 40, 60] # Choosing coeff moduli primes bit sizes
context.global_scale = 2**40

# Creating keys
keygen = KeyGenerator(context)
public_key = keygen.create_public_key()
secret_key = keygen.create_secret_key()
encryption_keys = {user : EncryptionKey(context, secret_key) for user in range(3)}

# Initializing Tenseal's Evaluator object
evaluator = Evaluator(context)

# Generating random vectors 'a', 'b'. These can be replaced by actual data points if needed.
np.random.seed(1729)
vector_size = 5
a = list(np.random.randn(vector_size))
b = list(np.random.randn(vector_size))

# Converting plaintext vectors into encrypted form using public-key encryption
cipher_a = encrypt(public_key, a)
cipher_b = encrypt(public_key, b)

# Performing elementwise multiplication on encrypted vectors
result = evaluator.multiply_plain(cipher_a, cipher_b)

# Decrypting result back to plaintext vector
decrypted_res = decrypt(secret_key, result)

print("Decrypted Result: ", decrypted_res)

# Verification that our results are accurate
assert all([abs((a[i]-b[i]) - decrypted_res[i]) < 1e-9 for i in range(len(a))]), "Verification failed"
print('Verified')
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Data Preprocessing Tools  Importing Libraries
# <jupyter_code>
# import pandas as pd
# import matplotlib.pyplot as plt
# import seaborn as sns
# import numpy as np
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Importing Dataset
# <jupyter_code>
# df = pd.read_csv('/content/sample_data/Social_Network_Ads.csv')
# X = df.iloc[:,:-1].values
# Y = df.iloc[:,-1].values
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Splitting dataset into Training set & Test Set
# <jupyter_code>
# from sklearn.model_selection import train_test_split
# X_train , X_test , Y_train , Y_test = train_test_split(X,Y, test_size= 0.25, random_state=0 )
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Feature Scaling
# <jupyter_code>
# from sklearn.preprocessing import StandardScaler
# sc = StandardScaler()
# X_train = sc.fit_transform(X_train)
# X_test = sc.transform(X_test)
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Training the Logistic Regression model on the training set
# <jupyter_code>
# from sklearn.linear_model import LogisticRegression
# classifier = LogisticRegression(random_state=0)
# classifier.fit(X_train,Y_train)
# <jupyter_output>
# <empty_output>
# <jupyter_text>
# Predicting new Results
# <jupyter_code>
# print(classifier.predict(sc.transform([[30,87000]])))
# <jupyter_output>
# [0]
# <jupyter_text>
# Visualising the Training set results
# <jupyter_code>
# from matplotlib.colors import ListedColormap
# X_set, y_set = sc.inverse_transform(X_train), Y_train
# X1, X2 = np.meshgrid(np.arange(start = X_set[:, 0].min() - 10, stop = X_set[:, 0].max() + 10, step = 0.25),
#                      np.arange(start = X_set[:, 1].min() - 1000, stop = X_set[:, 1].max() + 1000, step = 0.25))
# plt.contourf(X1, X2, classifier.predict(sc.transform(np.array([X1.ravel(), X2.ravel()]).T)).reshape(X1.shape),
#              alpha = 