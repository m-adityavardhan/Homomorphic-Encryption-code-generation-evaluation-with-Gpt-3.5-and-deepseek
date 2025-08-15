

import tenseal as ts
from numpy.random import randn
# Importing Tenseal for homomorphic encryption operations 

def main():
    # Create a context object which holds information about the type of encryption scheme being used
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 45, 50])
    
    # Generate keys for public and private use
    context.generate_galois_keys()
  
    # Encrypt data using these keys
    encryptor = ts.encryptor(context)

    # Define plaintext vectors 'a' and 'b'. Here we are generating them randomly using Numpy's built-in function "randn".
    a = [randn() for _ in range(3)]
    b = [randn() for _ in range(3)]

    # Convert lists into tensors that can be encrypted by TenSEAL
    pt_a = ts.ckks_vector(context, a)
    pt_b = ts.ckks_vector(context, b)

    # Encryption of Plaintext Vectors
    ct_a = encryptor.encrypt(pt_a)
    ct_b = encryptor.encrypt(pt_b)

    # Perform Homomorphic Addition Operation on Encrypted Data
    ct_c = ct_a + ct_b

    # Decrypt Resultant Ciphertext back to Plaintext Vector
    decryptor = ts.decryptor(context)
    pt_c = decryptor.decrypt(ct_c)

    print("Plaintext: ", a, "\n", b)
    print("\nResult after Homomorphic Addition :\n", pt_c[:len(a)])

if __name__ == "__main__":
    main()

def reverser(input):
	if len(input) == 0:		# base case when length of string becomes zero
		return input
	else:
		return reverser(input[1:]) + input[0]			# Recursive call

print('Enter a String')
strInput = str(raw_input())				# Take Input From User
reverseStrOutput = reverser(strInput)					# Call Function And Store Output In Variable
print ('Reversed Order Of Entered String Is: ', reverseStrOutput )		# Print Reversed String

