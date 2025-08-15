import numpy as np
import tenseal as ts

def test():
    # Setup context with specific parameters
    context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
    
    # Generate keys
    context.generate_galois_keys()
    context.global_scale = 2 ** 30

    # Create vectors to perform operations on
    vec1 = [i + 1 for i in range(10)]
    vec2 = [i - 1 for i in range(10)]

    # Encode vectors into Tenseal format
    encrypted_vec1 = ts.ckks_vector(context, vec1)
    encrypted_vec2 = ts.ckks_vector(context, vec2)

    # Multiply the vectors together
    product = encrypted_vec1 * encrypted_vec2

    # Decrypt the result
    decrypted_product = product.decrypt()

    # Calculate the expected value manually
    expected_product = [v1 * v2 for v1, v2 in zip(vec1, vec2)]

    # Check if the results match
    are_equal = np.array_equal(decrypted_product, expected_product)

    return are_equal

print("Test passed:" ,test())
<jupyter_output>
Test passed: True
<jupyter_text>
**Task 1: Import Libraries**
<jupyter_code>
from google.colab import drive
drive.mount('/content/drive')
%cd /content/drive/MyDrive/Colab Notebooks/Deep Learning Specialization/Week 1/Coursera Course/Assignment
ls
pip install dlib
import os
import cv2
import dlib
<jupyter_output>
<empty_output>
<jupyter_text>
**Task 2: Load Images & Detect Faces**
<jupyter_code>
detector = dlib.get_frontal_face_detector()
path = "images/"
for image in os.listdir(path):
    img = cv2.imread(os.path.join(path,image))
    gray = cv2.cvtColor(src=img, code=cv2.COLOR_BGR2GRAY)
    faces = detector(gray)
    for face in faces:
        x, y, w, h = face.left(), face.top(), face.right(), face.bottom()
        cv2.rectangle(img=img, pt1=(x,y), pt2=(w,h), color=(0,255,0), thickness=2)
    cv2.imshow(winname="Face Detection", mat=img)
    cv2.waitKey(delay=2000)
cv2.destroyAllWindows()
<jupyter_output>
<empty_output>
<jupyter_text>
**Task 3: Face Landmarks**
<jupyter_code>
predictor = dlib.shape_predictor('shape_predictor_68_face_landmarks.dat')
for image in os.listdir(path):
    img = cv2.imread(os.path.join(path,image))
    gray = cv2.cvtColor(src=img, code=cv2.COLOR_BGR2GRAY)
    faces = detector(gray)
    for face in faces:
        landmarks = predictor(image=gray, box=face)
        for n in range(0, 68):
            x = landmarks.part(n).x
            y = landmarks.part(n).y
            cv2.circle(img=img, center=(x, y), radius=3, color=(0, 255, 0), thickness=-1)
    cv2.imshow(winname="Landmark Detection", mat=img)
    cv2.waitKey(delay=2000)  
cv2.destroyAllWindows()
<jupyter_output>
<empty_output>
<jupyter_text>
**Task 4: Eye Detection using Haar Cascade Classifier**
<jupyter_code>
eye_cascade = cv2.CascadeClassifier('haarcascade_eye.xml')
for image in os.listdir(path):
    img = cv2.imread(os.path.join(path,image))
    gray = cv2.cvtColor(src=img, code=cv2.COLOR_BGR2GRAY)
    faces = detector(gray)
    for face in faces:
     