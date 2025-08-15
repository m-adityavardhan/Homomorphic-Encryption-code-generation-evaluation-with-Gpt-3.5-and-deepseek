# Import necessary libraries
import torch
import tenseal as ts

# Define the shapes
in_ch = 1
out_ch = 1
h = 10
w = 10
kh = 3
kw = 3

# Generate random input, weight, and bias tensors
input = torch.randn(1, in_ch, h, w)
weight = torch.randn(out_ch, in_ch, kh, kw)
bias = torch.randn(out_ch)

# Initialize the CKKS encoder and encryptor
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[40, 21, 21, 21, 21, 40])
encoder = ts.encoder(context)
encryptor = ts.encryptor(context, public_key=None)

# Encode and encrypt the input, weight, and bias tensors
enc_input = encoder.encode(input.flatten().tolist())
enc_weight = encoder.encode(weight.flatten().tolist())
enc_bias = encoder.encode(bias.tolist())

enc_input = encryptor.encrypt(enc_input)
enc_weight = encryptor.encrypt(enc_weight)
enc_bias = encryptor.encrypt(enc_bias)

# Perform homomorphic 2D convolution
enc_output = ts.conv2d(enc_input, enc_weight, enc_bias, h, w, kh, kw, out_ch)

# Decrypt and decode the homomorphic output
dec_output = encryptor.decrypt(enc_output)
dec_output = encoder.decode(dec_output)

# Compare with torch's output
torch_output = torch.nn.functional.conv2d(input, weight, bias, padding=0)
print("Homomorphic output matches Torch's output:", torch.allclose(dec_output.view(1, out_ch, h-kh+1, w-kw+1), torch_output))

# Add any additional commentary in code comments
