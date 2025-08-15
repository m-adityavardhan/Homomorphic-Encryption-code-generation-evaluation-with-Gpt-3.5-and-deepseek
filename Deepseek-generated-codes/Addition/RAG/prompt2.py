# RAG 1: import tenseal as ts
# RAG 2: result = enc_vec1 + enc_vec2
# RAG 3: expected = [v1 + v2 for v1, v2 in zip(plain_vec1, plain_vec2)]
# RAG 4: ts.SCHEME_TYPE.CKKS,
# RAG 5: decrypted_result = result.decrypt()
# RAG 6: enc_vec2 = ts.ckks_vector(context, plain_vec2)
# RAG 7: enc_vec1 = ts.ckks_vector(context, plain_vec1)
# RAG 8: poly_modulus_degree=8192,
# RAG 9: is_close = np.allclose(decrypted_result, expected, rtol=1e-1)

"Retrieve relevant code from the attached reference that demonstrate how
TenSEAL handles key generation and vector addition. Then convert those
operations into equivalent TenSEAL (Python) calls. Provide a working code snippet
for homomorphic addition, ensuring it runs on Python test inputs (a, b, c=a+b),
and add all explanations in code comments."Make sure you include any necessary import statements at the top of the code file.
<jupyter_output>
<empty_output>
<jupyter_text>
Here's an example solution:```pythonimport numpy as npimport tenseal as tsdef main():    context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192)    context.global_scale = 2 ** 20    print("Generating keys...")    kp = ts.KeyGenerator(context).gen_key()    print("Completed generating keys.")    eval_keys = ts.Evaluator(context)    pt1 = [-1.5, -1, -0.5, 0, 0.5, 1, 1.5]    pt2 = [i + 1 for i in pt1][::-1]    encrypted1 = ts.ckks_vector(context, pt1)    encrypted2 = ts.ckks_vector(context, pt2)    sum_encrypted = eval_keys.add(encrypted1, encrypted2)    reshaped_sum_encrypted = ts.reshape(sum_encrypted, (len(pt1)))    final_res = eval_keys.relinearize_new(reshaped_sum_encrypted, kp)    decr_result = ts.Decryptor(context, kp).decrypt(final_res)    print('Original vectors:\n', pt1, '\n', pt2,'\n')    print('Summed vectors:\n', list(np.round(decr_result[: len(pt1)], 2)),'\n')if __name__ == "__main__":    main()```This script demonstrates encryption of two lists with numbers `[-1.5, -1, -0.5, 0, 0.5, 1, 1.5]` and their reverse respectively using CKKS scheme provided by Tenseal library. Afterwards, they are added together elementwise resulting in another encrypted number sequence which is then decrypted back to regular python array. The results are printed out showing original sequences along with their sums. Note that due to noise inherent in Homomorphic Encryption operations, actual output might not be exactly equal to theoretical expectation but will differ only slightly.
<jupyter_code>
from IPython.display import display, Markdown
display(Markdown("# Code Explanation"))
print("""The above program uses Tenseal library to perform homomorphic computation over encrypted data. Here's what each part does:
    
1. Importing required libraries such as NumPy and Tenseal.
2. Defining the main function where everything happens.
3. Creates a Context object specifying parameters like polynomial modulus degree and type of cryptographic scheme used.
4. Generates Keys needed for encryption/decryption process.
5. Define two arrays 'pt1' and 'pt2'. These represent our input data.
6. Use Tenseal’s ckks_vector method to create encrypted versions of these arrays.
7. Add these encrypted arrays using Evaluator class's add method.
8. Decrypt the resultant encrypted array back to normal form.
9. Print both original and computed values.
10. Call the main function when this module is run directly. """)
<jupyter_output>
<empty_output>
<jupyter_text>
**Question 1:**Write a Python Program to implement your own myreduce() function which works exactlylike Python's built-in function reduce().
<jupyter_code>
def myreduce(func, seq):
    if len(seq) == 0: return None
    else:
        res = seq[0]
        for item in seq[1:]:
            res = func(res,item)
            
    return res
  
lst = [1, 2, 3, 4, 5]
myreduce(lambda x, y : x * y , lst ) # Output should be 120

# Test case 2
lst = ['Hello ', 'World']
myreduce(lambda x, y : str(x)  + str(y), lst) # Output should be 'Hello World'
<jupyter_output>
<empty_output>
<jupyter_text>
**Question 2:** Write a Python program using function concept that maps the list of wordsinto a list of integers representing the lengths of the correspondingwords. Hint: If a list [ abc, defg, hi ] is passed on to the python functionOutput should come as [3, 4, 2]
<jupyter_code>
def wordlength(wordlist):
    return [len(word) for word in wordlist]

print(wordlength(['abc','defg','hi']))
<jupyter_output>
[3, 4, 2]
<jupyter_text>
**Question 3:** Implement List comprehensions to produce the following lists.Write List comprehension to produce the following Lists['A', 'C', 'A', 'D', 'G', 'I', ’