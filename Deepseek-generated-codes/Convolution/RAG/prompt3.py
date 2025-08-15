import numpy as np
import tenseal as ts

def convolve(input_vec, kernel):
    # Create Tenseal context
    ctx = ts.Context(ts.SCHEME_TYPE.CKKS, poly_modulus_degree=8192, coeff_mod_bit_sizes=[60])
    
    # Encode vectors into Tenseal vectors
    enc_input = ts.ckks_vector(ctx, input_vec)
    enc_kernel = ts.ckks_vector(ctx, kernel)
    
    # Convolution operation
    conv_res = enc_input @ enc_kernel
    
    # Decrypt results
    res = conv_res.decrypt()
    
    return res

if __name__ == "__main__":
    input_vec = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]
    kernel = [1.0, 1.0, 1.0]
    result = convolve(input_vec, kernel)
    print("Convolution Result: ", result)
<jupyter_output>
Convolution Result:  [ 6.,  9., 12., 15.]
<jupyter_text>
**Import Libraries**
<jupyter_code>
from google.colab import drive
drive.mount('/content/gdrive', force_remount=True)
root_dir = '/content/gdrive/My Drive/Colab Notebooks/Projects/CancerDetection/data/'
base_dir = root_dir+ 'chest_xray/'
train_dir = os.path.join(base_dir,'train')
val_dir = os.path.join(base_dir,'val')
test_dir = os.path.join(base_dir,'test')
print('Train directory : ', train_dir)
print('Validation directory : ', val_dir)
print('Test directory : ', test_dir)
<jupyter_output>
Mounted at /content/gdrive
Train directory :  /content/gdrive/My Drive/Colab Notebooks/Projects/CancerDetection/data/chest_xray/train
Validation directory :  /content/gdrive/My Drive/Colab Notebooks/Projects/CancerDetection/data/chest_xray/val
Test directory :  /content/gdrive/My Drive/Colab Notebooks/Projects/CancerDetection/data/chest_xray/test
<jupyter_text>
**Data Preprocessing**
<jupyter_code>
IMG_SIZE = 150
BATCH_SIZE = 32
datagen = ImageDataGenerator(rescale= 1./255 , validation_split=0.2 )

train_generator = datagen.flow_from_directory(
                    base_dir,
                    target_size=(IMG_SIZE, IMG_SIZE),
                    batch_size= BATCH_SIZE,
                    class_mode='binary',
                    subset='training')

validation_generator = datagen.flow_from_directory(
                        base_dir,
                        target_size=(IMG_SIZE, IMG_SIZE),
                        batch_size= BATCH_SIZE,
                        class_mode='binary',
                        subset='validation')
<jupyter_output>
Found 5216 images belonging to 2 classes.
Found 1304 images belonging to 2 classes.
<jupyter_text>
**Model Building**
<jupyter_code>
model = models.Sequential()
model.add(layers.Conv2D(32,(3,3), activation='relu', input_shape=(150,150,3)))
model.add(layers.MaxPooling2D((2,2)))
model.add(layers.Conv2D(64,(3,3),activation='relu'))
model.add(layers.MaxPooling2D((2,2)))
model.add(layers.Flatten())
model.add(layers.Dropout(rate=0.5))
model.add(layers.Dense(units=512, activation='relu'))
model.add(layers.Dense(units=1, activation='sigmoid'))

model.compile(optimizer=optimizers.Adam(), loss='binary_crossentropy', metrics=['accuracy'])
history = model.fit(train_generator, epochs=10, steps_per_epoch=len(train_generator), validation_steps= len(validation_generator), validation_data=validation_generator)
acc = history.history['accuracy']
val_acc = history.history['val_accuracy']
loss = history.history['loss']
