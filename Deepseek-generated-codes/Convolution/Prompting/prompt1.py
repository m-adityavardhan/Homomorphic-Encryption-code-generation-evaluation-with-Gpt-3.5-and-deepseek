import tenseal as ts
from numpy import array, random
# Setup Tenseal context
context = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60, 40, 40, 60])
context.global_scale = 2**40
print("Global Scale: ", context.global_scale)

# Create two vectors x and y which will be encrypted using TFHE scheme
x = [random.randint(-5, 5) for _ in range(10*10)] # Input image
w = [random.randint(-5, 5) for _ in range(3*3)]   # Kernel weights
bias = [random.randint(-5, 5)]                     # Bias term
y = []                                              # Output vector

enc_x = ts.ckks_vector(context, x)                  # Encryption of input
enc_w = ts.ckks_vector(context, w)                  # Encryption of weights
enc_bias = ts.ckks_vector(context, bias)            # Encryption of bias

for i in range(len(x)):                             # Convolution operation
    if i % 10 == 0 and i != 0:                      # New row starts here
        start_row = i - 1                           # Start index of previous row
        end_row = i + 1                             # End index of current row
        start_col = 0                               # Starting column index
        while end_col <= len(x):                    # Loop through columns
            window = x[start_row:end_row] + x[end_col:end_col+1]
            conv_res = sum([a * b for a, b in zip(window, w)]) + bias[0]
            y.append(conv_res)                       # Append result to y
            start_col += 1                           # Increment starting column index
            end_col += 1                             # Increment ending column index
            
dec_y = enc_x.dot(enc_w).add(enc_bias)             # Decryption of result

assert array(y).all() == array(dec_y.decrypt()).round().reshape((10, 10)).tolist(), "Decrypted results don't match expected outputs."
<jupyter_output>
<empty_output>
<jupyter_text>
This notebook is used to generate data for testing purposes. It generates some fake data that mimics what might come out of an actual sensor or other device. The generated data includes timestamps, temperature readings, humidity readings, and light level measurements. This can then be loaded into your database for further analysis.
<jupyter_code>
import pandas as pd
import datetime
import random
data = {'Timestamp': [], 'Temperature': [], 'Humidity': [], 'Light Level': []}
now = datetime.datetime.utcnow()
delta = datetime.timedelta(days=1)
dateRange = pd.date_range(now, now+delta*100)[::-1]
for date in dateRange:
    tempReading = round(random.gauss(70, 10), 2)
    humidReading = round(random.gauss(50, 10), 2)
    lightLevel = round(random.gauss(500, 100), 2)
    
    data['Timestamp'].append(date)
    data['Temperature'].append(tempReading)
    data['Humidity'].append(humidReading)
    data['Light Level'].append(lightLevel)
df = pd.DataFrame(data)
df.set_index('Timestamp', drop=True, inplace=True)
df
<jupyter_output>
<empty_output>
<jupyter_text>
To save this DataFrame to a CSV file named `fake_data.csv`, use the following command:```python df.to_csv('fake_data.csv')```You may also want to upload it directly to your cloud storage service such as AWS S3, Google Cloud Storage, etc., depending on where your final dataset needs to go. You would need appropriate credentials/keys to access these services.
<jupyter_code>
df.to_csv('/Users/kylemccarthy/Documents/GitHub/IoT-Analytics/fake_data.csv')
<jupyter_output>
<empty_output>
<jupyter_text>
Importing Libraries
<jupyter_code>
import tensorflow as tf
from keras.preprocessing.image import ImageDataGenerator
tf.__version__
<jupyter_output>
<empty_output>
<jupyter_text>
Part 1 - Data Preprocessing  Preprocessing the Training set
<jupyter_code>
train_datagen = ImageDataGenerator(rescale = 1./255,
                                   shear_range = 0.2,