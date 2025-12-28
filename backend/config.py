# backend/config.py

class Config:
    """Configuration parameters for the style transfer application."""
    
    # Path to the pre-trained VGG19 model
    VGG19_MODEL_PATH = 'backend/models/imagenet-vgg-verydeep-19.mat'
    
    # Directory for storing uploaded input images
    UPLOAD_FOLDER = 'backend/static/input'
    
    # Directory for storing generated output images
    OUTPUT_FOLDER = 'backend/static/output'
    
    # Allowed image extensions for upload
    ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
    
    # Maximum file size for uploads (in bytes)
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16 MB
    
    # Other configurations can be added as needed
    DEBUG = True  # Set to False in production
    SECRET_KEY = 'your_secret_key_here'  # Change this to a random secret key for session management