import tenseal as ts
from sklearn.preprocessing import MinMaxScaler
import numpy as np
# Import PyTorch for comparison with encrypted results
import torch
import torch.nn as nn
import torch.nn.functional as F

def create_ckks_encryption(poly_mod_degree: int = 4096):
    """Creates an instance of TensealContext using CKKS scheme"""
    
    context = ts.context(ts.SCHEME_TYPE.CKKS, poly_mod_degree)
    # Set number of levels based on expected size of input vectors
    context.set_context_params(levels=35, coeff_mod_bit_sizes=[60])
    return context

class ConvLayer(torch.nn.Module):
    def __init__(self, kernel_size:int, stride:int, padding:int):
        super().__init__()
        
        self.kernel_size = kernel_size
        self.stride = stride
        self.padding = padding
      
    def forward(self, x, w, b):
        y = F.conv2d(x, w, b, self.stride, self.padding)
        return y

if __name__ == "__main__":
  
    batch_size = 1
    channels_in = 8
    height_in = 7
    width_in = 7
    channels_out = 32
    kernel_size = 3
    stride = 1
    padding = 1
    
    # Create encryption parameters
    encryptor = create_ckks_encryption()
    
    # Generate random inputs/weights/biases
    x = torch.rand((batch_size, channels_in, height_in, width_in))
    w = torch.rand((channels_out, channels_in, kernel_size, kernel_size))
    b = torch.rand((channels_out))
    
    # Encode data into polynomials
    ptx = ts.ckks_vector(encryptor, x.reshape(-1).tolist())
    ptw = ts.ckks_matrix(encryptor, w.flatten().tolist())
    ptb = ts.ckks_vector(encryptor, b.tolist())
    
    convlayer = ConvLayer(kernel_size, stride, padding)
    out_pt = convlayer(ptx, ptw, ptb)
    
    # Decrypt result
    out_dec = [el.decrypt() for el in out_pt]
    out_np = np.array(out_dec).reshape(batch_size, channels_out, -1, -1)
    
    print("PyTorch Output Shape : ", out_np.shape)
<jupyter_output>
<empty_output>
<jupyter_text>
**Import Libraries**
<jupyter_code>
%matplotlib inline
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns; sns.set()
import numpy as np
<jupyter_output>
<empty_output>
<jupyter_text>
**Load Dataset**
<jupyter_code>
url = 'https://raw.githubusercontent.com/justmarkham/pandas-videos/master/data/ufo.csv'
df = pd.read_csv(url)
<jupyter_output>
<empty_output>
<jupyter_text>
**Data Exploration & Cleaning**
<jupyter_code>
print('Shape', df.shape)
display(df.head())
print("\nMissing Values:\n", df.isnull().sum())
df = df.dropna()
print("\nAfter Dropping Missing Values\nNew shape:", df.shape)
<jupyter_output>
Shape (182, 5)
<jupyter_text>
**Visualization** **Histogram Plotting**
<jupyter_code>
plt.hist(df['Seconds'], bins= 30 , edgecolor='black')
plt.title('UFO Sightings Over Time')
plt.xlabel('Time (seconds since epoch start)')
plt.ylabel('Number of UFO sightings');
<jupyter_output>
<empty_output>
<jupyter_text>
**Scatter plot**
<jupyter_code>
plt.scatter(df['Seconds'], df['Latitude'])
plt.title('UFO Sightings Latitudes over time')
plt.xlabel('Time (since epoch start)')
plt.ylabel('Latitude');
<jupyter_output>
<empty_output>
<jupyter_text>
**Box plots**
<jupyter