from PIL import Image
import numpy as np
import os

def load_image(image_path):
    image = Image.open(image_path).convert('RGB')
    return image

def preprocess_image(image, target_size=(224, 224)):
    image = image.resize(target_size, Image.LANCZOS)
    image_array = np.array(image).astype(np.float32)
    image_array = image_array / 255.0  # Normalize to [0, 1]
    image_array = np.expand_dims(image_array, axis=0)  # Add batch dimension
    return image_array

def save_image(image_array, save_path):
    image_array = np.squeeze(image_array)  # Remove batch dimension
    image_array = (image_array * 255).astype(np.uint8)  # Convert to [0, 255]
    image = Image.fromarray(image_array)
    image.save(save_path)

def ensure_directory_exists(directory):
    if not os.path.exists(directory):
        os.makedirs(directory)