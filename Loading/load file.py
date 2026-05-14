import h5py

with h5py.File("diab_retina_app/model/converted_keras/keras_model.h5", "r") as file:
    print("Keys:", list(file.keys()))
import h5py

with h5py.File('diab_retina_app/model/converted_keras/keras_model.h5', 'r') as f:
    print("Keys:", list(f.keys()))
    for layer in f['model_weights']:
        print("Layer:", layer)

