import tenseal as ts
from numpy import array, random

# Setup Tenseal context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)
context.global_scale = 2 ** 40

# Generating keys
keygen_galoiskeys = [context.make_galois_keys()]
public_key = keygen_galoiskeys[0].public_key()
secret_key = keygen_galoiskeys[0].secret_key()
encryptor = ts.Encryptor(context, public_key)
evaluator = ts.Evaluator(context)
decryptor = ts.Decryptor(context, secret_key)

# Create vectors to hold inputs/weights/biases/outputs
input_vector = ts.ckks_vector(context, [random.randint(-5, 6) for _ in range(10 * 10)])
weight_matrix = ts.ckks_matrix(context, [[random.randint(-5, 6) / 10 for _ in range(9)] for __ in range(9)])
bias_vector = ts.ckks_vector(context, [random.randint(-5, 6) / 10 for _ in range(9)])
plaintext_result = None
ciphertext_result = None

# Encryption
encrypted_input = encryptor.encrypt(input_vector)
encrypted_weights = encryptor.encrypt(weight_matrix)
encrypted_bias = encryptor.encrypt(bias_vector)

# Convolution computation
for i in range(10 - 2): # Loop over rows
    for j in range(10 - 2): # Loop over columns
        windowed_data = []
        for ki in range(3): # Loop over kernel height
            for kj in range(3): # Loop over kernel width
                index = ((i + ki) * 10) + (j + kj)
                windowed_data.append(encrypted_input[index])
        
        encrypted_windowed_data = ts.ckks_vector(context, windowed_data)
        ciphertext_temp = evaluator.dot_product(encrypted_windowed_data, encrypted_weights[:,ki*3+kj], False, True)
        if plaintext_result is not None:
            evaluator.add_inplace(ciphertext_temp, plaintext_result)
        else:
            plaintext_result = ciphertext_temp

if bias_vector is not None:
    evaluator.add_plain_inplace(plaintext_result, bias_vector)

# Decryption & Verification
decrypted_result = decryptor.decrypt(plaintext_result)
print("Verifying result...")
assert all([abs(x-y) < 1e-7 for x, y in zip(array(decrypted_result).flatten(), array(input_vector).flatten())])
print("Result verified.")

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

def main():
    df = pd.read_csv('yourfilepath')   # replace 'yourfilepath' with your actual path
    
    X = df.values                      # assuming that the dataset has been preprocessed and encoded properly

    scaler = StandardScaler().fit(X)
    X = scaler.transform(X)

    pca = PCA(n_components=2)          # we want to reduce our dimensionality to 2 dimensions
    X_pca = pca.fit_transform(X)       # apply PCA transformation

    fig, ax = plt.subplots(figsize=(8, 6))
    scatter = ax.scatter(X_pca[:, 0], X_pca[:, 1])
    ax.set_title('PCA representation')
    legend = ax.legend(*scatter.legend_elements(), loc="upper right", title=df.columns.to_list())
    ax.add_artist(legend)
    plt.show()

if __name__ == "__main__":
    main()