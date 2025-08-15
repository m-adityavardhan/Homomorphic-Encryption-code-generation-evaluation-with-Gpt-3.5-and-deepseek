import tenseal as ts
import numpy as np

# 1) TenSEAL context setup
context = ts.context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60],
)
context.global_scale = 2**40
context.generate_galois_keys()

# 2) Your plaintext data
input_data = [
    [1.0, 2.0, 3.0],
    [4.0, 5.0, 6.0],
    [7.0, 8.0, 9.0],
]
kernel_data = [
    [1.0, 2.0],
    [3.0, 4.0],
]

# 3) Encrypt every scalar as a 1‑slot CKKS vector
enc_input = [
    [ts.ckks_vector(context, [val]) for val in row]
    for row in input_data
]
enc_kernel = [
    [ts.ckks_vector(context, [val]) for val in row]
    for row in kernel_data
]

# 4) Prepare output dimensions
in_h, in_w = len(input_data), len(input_data[0])
k_h, k_w = len(kernel_data), len(kernel_data[0])
out_h = in_h - k_h + 1
out_w = in_w - k_w + 1

# 5) Homomorphic convolution
enc_output = [[None] * out_w for _ in range(out_h)]
for i in range(out_h):
    for j in range(out_w):
        # start from encrypted zero
        total = ts.ckks_vector(context, [0.0])
        # accumulate kernel⋅patch products
        for m in range(k_h):
            for n in range(k_w):
                total = total + (enc_input[i + m][j + n] * enc_kernel[m][n])
        enc_output[i][j] = total

# 6) Decrypt to recover your result
dec_output = [
    [enc_output[i][j].decrypt()[0] for j in range(out_w)]
    for i in range(out_h)
]

print("Decrypted convolution result:\n",np.array(dec_output))


# --- Comparison with expected plaintext convolution ---

# Compute expected result using numpy (valid convolution)
input_np  = np.array(input_data)
kernel_np = np.array(kernel_data)
expected = np.zeros((out_h, out_w))
for i in range(out_h):
    for j in range(out_w):
        expected[i, j] = np.sum(
            input_np[i:i + k_h, j:j + k_w] * kernel_np
        )

print("Expected (plaintext) convolution result:\n",expected)

# Verify closeness
is_close = np.allclose(dec_output, expected, atol=1e-1)
print(f"Is correct: {is_close}")