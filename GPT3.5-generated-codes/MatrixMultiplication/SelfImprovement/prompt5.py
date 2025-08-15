The code provided is well-structured and demonstrates the use of homomorphic encryption for matrix multiplication using TenSEAL. Here are some additional suggestions for improvement:

1. **Error Handling**: It's a good practice to include error handling in the code, especially when working with sensitive operations like encryption. You can add try-except blocks to catch and handle any potential errors that may arise during encryption, decryption, or matrix operations.

2. **Optimization**: To optimize the performance of the code, you can consider batching multiple operations together to reduce the number of encryption and decryption operations. This can help improve efficiency, especially when dealing with larger matrices.

3. **Documentation**: Adding comments or docstrings to explain the purpose of each section of the code can make it more understandable for others who may read or work with the code in the future.

4. **Variable Naming**: Using descriptive variable names can enhance the readability of the code. For example, instead of `enc_A` and `enc_B`, you could use names like `encrypted_A` and `encrypted_B` to make the code more self-explanatory.

Overall, the code is well-written and provides a good foundation for working with homomorphic encryption in a matrix multiplication scenario.