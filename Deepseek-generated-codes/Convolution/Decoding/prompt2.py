from tenseal import *
import numpy as np

# Setup Tenseal context with batching and level scheme
context = Context(ContextOptions(4096, 135, 70)) # Choose your own parameters here
context.generate_galois_keys()
encryptor = Encryptor(context, PublicKey(context))
evaluator = Evaluator(context)

def conv2d(x: list[list], w: list[list], b):
    """Perform 2D Convolution"""
    
    x_enc = [Plaintext([xij]) for xi in x for xij in xi]   # encrypt input data
    encrypted_result = []                                 # store results

    for wi in w:                                          # iterate over filters/weights
        w_enc = Plaintext([wij for wik in wi for wij in wik])      # encrypt filter weights
        
        convolved = evaluator.multiply_plain(x_enc, w_enc)       # perform multiplication
        summed = reducer.sum(convolved)                         # reduce by adding up all elements
        res = evaluator.add_plain(summed, Plaintext([b]))          # add bias
        encrypted_result.append(res)                            # append result

    return encrypted_result                                  # return encrypted results

def test():
    """Test function"""

    x = [[1, 2, -1], [-3, 4, -2]]                           # example inputs
    w = [[1, 1, 1], [1, -1, -1], [-1, -1, -1]]              # example filters/weights
    b = 2                                                    # example bias

    encrypted_results = conv2d(x, w, b)                      # get encrypted results

    decryptor = Decryptor(context)                          # setup decryption tool
    results = [decryptor.decrypt(er) for er in encrypted_results]  # decrypt results

    print("Input:\n", x)                                    # print original input
    print("\nWeights:\n", w)                                # print weights
    print("\nBias:\n", b)                                   # print bias
    print("\nDecrypted Results:\n", results)                # print decrypted results

test()
