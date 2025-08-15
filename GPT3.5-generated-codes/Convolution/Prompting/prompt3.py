
import tenseal as ts
import numpy as np
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
encoder = ts.encoder.CKKSEncoder(context)
input_matrix = np.random.rand(10, 10)
kernel_matrix = np.random.rand(3, 3)
encrypted_input = [encoder.encode(input_matrix[:, i]) for i in range(10)]
encrypted_kernel = [encoder.encode(kernel_matrix[:, i]) for i in range(3)]
result = np.zeros((8, 8))
for i in range(8):
    for j in range(8):
        result[i, j] = sum([encoder.decode(encrypted_input[i+k][j+l] * encrypted_kernel[k][l]) for k in range(3) for l in range(3)])
decrypted_result = encoder.decode(result)
# Compare the result with torch implementation
import torch
input_tensor = torch.tensor(input_matrix).unsqueeze(0).unsqueeze(0)
kernel_tensor = torch.tensor(kernel_matrix).unsqueeze(0).unsqueeze(0)
conv = torch.nn.Conv2d(1, 1, kernel_size=3, padding=0, bias=False)
conv.weight.data = kernel_tensor
torch_result = conv(input_tensor).squeeze().detach().numpy()

# Check if the decrypted result matches the torch result
assert np.allclose(decrypted_result, torch_result, atol=1e-3)
print("Convolution operation successful!")
