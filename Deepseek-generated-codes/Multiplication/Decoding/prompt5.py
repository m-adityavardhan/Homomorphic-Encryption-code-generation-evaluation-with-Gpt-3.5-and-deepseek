from tenseal import *
import numpy as np

def test_tenseal():
    # Initialize TEN-SEAL context
    context = Context(scheme_type=SchemeType.CKKS)
    context.global_scale = 2 ** 30
    sec_level_q = 150
    sec_level_p = 40
    poly_modulus_degree = 8192
    
    # Generate keys
    kp = KeyGenerator(context).gen_key_pair()
    encryptor = Encryptor(context, kp.public_key)
    evaluator = Evaluator(context)
    decryptor = Decryptor(context)

    # Create vectors to hold encrypted data
    pt_a = [np.random.randint(-10, 10)]
    pt_b = [np.random.randint(-10, 10)]
    print("Plaintexts: ", pt_a[0], "and", pt_b[0])
  
    # Encryption
    ct_a = encryptor.encrypt(pt_a)
    ct_b = encryptor.encrypt(pt_b)

    # Multiplication
    ct_c = evaluator.multiply_plain(ct_a, ct_b)

    # Decryption
    pt_c = decryptor.decrypt(ct_c)
    print("Result after decryption: ", pt_c[0] - pt_a[0] * pt_b[0])
test_tenseal()
