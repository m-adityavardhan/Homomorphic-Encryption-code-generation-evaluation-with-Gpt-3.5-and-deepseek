from tenseal import *
import numpy as np

def create_ckks_context(poly_modulus_degree: int = 4096):
    # Create context object and set parameters
    ctx = Context()
    ctx.set_context_params(scheme_type.CKKS, poly_modulus_degree)
    
    return ctx

# Function to generate random complex numbers
def gen_complex():
  real = np.random.randn()
  imag = np.random.randn()
  
  return complex(real,imag)

def main():
    # Setup TensealContext
    context = create_ckks_context()

    # Generate two vectors of size n with random complex values
    vec1 = [gen_complex() for _ in range(5)]
    vec2 = [gen_complex() for _ in range(5)]

    # Encode them into encrypted form
    enc_vec1 = [EncryptedArray(context, [np.real(x), np.imag(x)]) for x in vec1]
    enc_vec2 = [EncryptedArray(context, [np.real(y), np.imag(y)]) for y in vec2]

    # Compute their dot products
    result = []
    for i in range(len(enc_vec1)):
        res = enc_vec1[i].dot(enc_vec2[i])
        result.append(res + res.rotate(32))
        
    # Decrypt results
    dec_result = [ctx_admin.decrypt(r) for r in result]

if __name__ == "__main__":
    main()
# ```
# This script creates an instance of `Tenseal`'s `Context` class that uses the homomorphic encryption scheme called CKKS. It generates two lists of five elements each containing randomly generated complex numbers. These are encoded into encrypted forms by splitting each number into its real part and imaginary part. The program computes the dot product of these two sets of numbers elementwise, adds some noise, and finally decrypts the resulting sums back into plaintext. Note that this is just one way to implement such computation; other methods could be used depending on specific requirements. Also note that due to limitations in current version of Tenseal library, we can only perform operations between same length arrays. So if lengths vary, additional steps would need to be taken like padding shorter array with zeros before performing operation.

# Weaknesses identified from above code snippet:
# 1. There seems no error handling mechanism present which might lead to unexpected behavior during runtime.
# 2. No validation checks have been performed whether both input vectors contain equal amount of data points. This may cause issues when trying to compute the dot product.
# 3. In the end there is no print statement showing output of the computed dot product.
# Improvements suggested:
# 1. Add try/except blocks around critical sections of code to handle potential errors gracefully.
# 2. Implement check to ensure both input vectors contain exactly the same number of elements prior to proceeding with calculation.
# 3. Print out the calculated dot product after decryption process.
# '''


from tenseal import *
import numpy as np

def create_ckks_context(poly_modulus_degree: int = 8192):
    # Create context object and set parameters
    ctx = Context()
    ctx.set_context_params(scheme_type.CKKS, poly_modulus_degree)
    
    return ctx

# Function to generate random complex numbers
def gen_complex():
  real = np.random.randn()
  imag = np.random.randn()
  
  return complex(real,imag)

def validate_