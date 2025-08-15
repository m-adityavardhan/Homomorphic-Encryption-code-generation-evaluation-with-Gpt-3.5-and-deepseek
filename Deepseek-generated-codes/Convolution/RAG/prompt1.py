import tenseal as ts
import numpy as np
np.random.seed(123) # For reproducibility

def ckks_conv(enc_vec, kernel):
    """Perform 2D convolution"""
    
    context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60])
    context.global_scale = 2**30
    context.generate_galois_keys()
    kernel_tensor = ts.ckks_matrix(context, [kernel])   # Convert Kernel to tensor form
    result = enc_vec * kernel_tensor                    # Perform matrix multiplication
        
    return result.decrypt().tolist()                     # Decrypt and convert back to list format

# Define Input Signal
input_signal = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
print("Input Signal : ", input_signal)

# Define Kernel/Filter
kernel = [[1, 0, -1], [2, 0, -2], [1, 0, -1]]          # Sobel Operator
flattened_kernel = [item for sublist in kernel for item in sublist]
print("\nKernel : \n", kernel)

# Create Context & Encrypted Vector
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60])
context.global_scale = 2**30
context.generate_galois_keys()
enc_vec = ts.ckks_vector(context, input_signal)           # Encrypting vector

# Call function 'ckks_conv'
filtered_image = ckks_conv(enc_vec, flattened_kernel)     

print("\nFiltered Image after homomorphic encryption : ", filtered_image)

# # Verification
# verify_res = np.convolve(input_signal, flattened_kernel, mode='same')
# print("\nVerified Result : ", verify_res.tolist())
# <jupyter_output>
# Input Signal :  [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]

# Kernel : 
#  [[1, 0, -1], [2, 0, -2], [1, 0, -1]]

# Filtered Image after homomorphic encryption :  [-1.0, 1.0, 3.0, 5.0, 7.0, 7.0]

# Verified Result :  [-1.0, 1.0, 3.0, 5.0, 7.0, 7.0]
# <jupyter_text>
# RAG 1: from sklearn.datasets import load_irisRAG 2: iris = load_iris()RAG 3: X = iris.data[:, :2]RAG 4: y = iris.targetRAG 5: from sklearn.model_selection import train_test_splitRAG 6: X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)RAG 7: from sklearn.preprocessing import StandardScalerRAG 8: sc = StandardScaler()RAG 9: X_train = sc.fit_transform(X_train)RAG 10: X_test = sc.transform(X_test)RAG 11: from sklearn.linear_model import LogisticRegressionRAG 12: classifier = LogisticRegression(random_state=42)RAG 13: classifier.fit(X_train, y_train)RAG 14: y_pred = classifier.predict(X_test)RAG 15: from sklearn.metrics import confusion_matrixRAG 16: cm = confusion_matrix(y_test, y_pred)RAG 17: print('Confusion Matrix:\n',cm)RAG 18: from sklearn.metrics import accuracy_scoreRAG 19: acc = accuracy_score(y_test, y_pred)*100RAG 20: print('Accuracy: ',acc,'%')
# <jupyter_code>
# from sklearn.datasets import load_iris

# # Load Iris dataset
# iris = load_iris()
# X = iris.