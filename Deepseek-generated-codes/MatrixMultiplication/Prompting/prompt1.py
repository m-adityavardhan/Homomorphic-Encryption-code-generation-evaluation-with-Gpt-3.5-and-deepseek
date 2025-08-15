import tenseal as ts
import numpy as np
# Import PyTorch tensors if needed
import torch

def main():
    # Initialize context using Tenseal's encryption parameters
    ctx = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    
    # Generate a random key pair: public and secret keys
    pub_key, sec_key = ctx.generate_key()

    # Set the context
    ctx.make_current()

    # Create two random vectors A and B
    vec_a = [np.random.randint(-5, high=5) for _ in range(10)]
    vec_b = [np.random.randint(-5, high=5) for _ in range(10)]

    print("Vector A: ",vec_a)
    print("Vector B: ",vec_b)
        
    # Encode vector into encrypted form
    enc_vec_a = ts.ckks_vector(ctx, vec_a)
    enc_vec_b = ts.ckks_vector(ctx, vec_b)

    # Perform dot product operation on encrypted data
    result = enc_vec_a @ enc_vec_b

    # Decryption of results
    result_dec = ts.decrypt(result)
  
    # Calculating actual dot product using Torch
    tensor_a = torch.tensor(vec_a)
    tensor_b = torch.tensor(vec_b)
    true_res = torch.dot(tensor_a, tensor_b).item()
      
    print("\nDot Product Result :",true_res )
    print('\nEncrypted Dot Product Result :', result_dec)
       
if __name__ == "__main__":
    main()