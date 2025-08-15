# Import necessary libraries
import tenseal as ts
import numpy as np

# Define the function to generate homomorphic multiplier snippets using beam search
def generate_homomorphic_multiplier_snippets(beam_size):
    # Initialize the beam search with an empty list
    beam = [("", 0)]
    
    # Loop through the beam search process
    for _ in range(10):  # Number of iterations for beam search
        new_beam = []
        for snippet, score in beam:
            for op in ["+", "-", "*"]:
                new_snippet = snippet + op
                new_score = score + 1  # Score function to be defined based on constraints
                new_beam.append((new_snippet, new_score))
        
        # Keep only the top beam_size snippets
        beam = sorted(new_beam, key=lambda x: x[1])[:beam_size]
    
    # Return the best snippet
    return beam[0][0]

# Generate the best homomorphic multiplier snippet using beam search with beam size of 3
best_snippet = generate_homomorphic_multiplier_snippets(3)

# Create a TenSEAL context
context = ts.context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])

# Generate keys
public_key, secret_key = context.keygen()

# Encrypt the inputs a and b
a = 5
b = 7
enc_a = ts.ckks_vector(context, [a])
enc_b = ts.ckks_vector(context, [b])

# Encrypt the output c=a*b using the best snippet
enc_c = eval(best_snippet)

# Decrypt the result
dec_c = enc_c.decrypt(secret_key)

# Confirm correctness
print(f"The result of {a} * {b} is: {dec_c}")
