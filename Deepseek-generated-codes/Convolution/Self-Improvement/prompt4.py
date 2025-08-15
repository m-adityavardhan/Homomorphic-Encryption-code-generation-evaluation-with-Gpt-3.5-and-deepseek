# Importing required libraries
import tenseal as ts
from sklearn.datasets import make_classification
import numpy as np
np.random.seed(42) # For reproducibility
import torch
torch.manual_seed(42) # For reproducibility

# Creating random data
X, _ = make_classification(n_features=2, n_redundant=0, n_informative=2, n_clusters_per_class=1, n_classes=3)
x1 = X[:,0].reshape(-1,1).astype('float64')
x2 = X[:,1].reshape(-1,1).astype('float64')

# Initializing Tenseal context
context = ts.Context()
context.global_scale = 2**20

# Converting to tensors
pt_tensor1 = torch.Tensor(x1)
pt_tensor2 = torch.Tensor(x2)

# Encrypting tensors
ts_ciphertext1 = ts.ckks.encrypt(context, pt_tensor1)
ts_ciphertext2 = ts.ckks.encrypt(context, pt_tensor2)

# Homomorphically computing dot product
result = ts_ciphertext1 * ts_ciphertext2

# Decryption & converting back to numpy array
dec_result = ts.ckks.decrypt(context, result)
final_res = np.array(dec_result[0]).flatten().real
print("Decrypted Result: ", final_res)

# Comparing results with PyTorch's linear layer
layer = torch.nn.Linear(in_features=2, out_features=1, bias=True)
layer.weight.data = torch.tensor([[1., -1.]])  
layer.bias.data   = torch.tensor([0.5])   

pt_tensor = torch.cat((pt_tensor1, pt_tensor2), dim=1)
pt_output = layer(pt_tensor)

print("\nPyTorch Output: \n", pt_output.detach().numpy())
assert np.allclose(final_res, pt_output.detach().numpy()), "The outputs do not match!"
# <jupyter_output>
# Decrypted Result:  [ 9.875e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01
#  -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01
#  -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01
#  -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01
#  -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01
#  -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01
#  -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01
#  -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01 -1.000e+01
#  -1.000e+01 -