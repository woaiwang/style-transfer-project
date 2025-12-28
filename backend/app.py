from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os
from core.style_transfer import StyleTransfer

app = Flask(__name__)
CORS(app)

# Configurations
app.config['UPLOAD_FOLDER'] = os.path.join(os.getcwd(), 'static/input')
app.config['OUTPUT_FOLDER'] = os.path.join(os.getcwd(), 'static/output')
app.config['STYLE_FOLDER'] = os.path.join(os.getcwd(), 'static/style_images')
app.config['MODEL_PATH'] = os.path.join(os.getcwd(), 'models/imagenet-vgg-verydeep-19.mat')

# Ensure directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)
os.makedirs(app.config['STYLE_FOLDER'], exist_ok=True)

# Initialize model
print("Initializing model... this might take a few seconds.")
try:
    style_transfer = StyleTransfer(model_path=app.config['MODEL_PATH'])
    print("Model loaded successfully.")
except Exception as e:
    print(f"Error loading model: {e}")
    style_transfer = None

@app.route('/upload', methods=['POST'])
def upload_image():
    if not style_transfer:
        return jsonify({'error': 'Model not loaded correctly'}), 500

    if 'image' not in request.files:
        return jsonify({'error': 'No image part'}), 400

    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    if file:
        # Save uploaded content image
        input_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(input_path)

        # Van Gogh style image path (ensure you place Van Gogh's image here)
        style_path = os.path.join(app.config['STYLE_FOLDER'], 'vangogh.jpg')
        
        # Use default logic if Van Gogh image is not found
        if not os.path.exists(style_path):
            style_path = None 

        try:
            # Perform style transfer
            output_image, output_filename = style_transfer.transfer(input_path, style_path)

            # Save the result image
            output_path = os.path.join(app.config['OUTPUT_FOLDER'], output_filename)
            output_image.save(output_path)

            return jsonify({
                'message': 'Transfer complete',
                'output_url': f'http://localhost:5000/static/output/{output_filename}'
            }), 200
        except Exception as e:
            print(e)
            return jsonify({'error': str(e)}), 500

@app.route('/static/output/<path:filename>')
def serve_output(filename):
    return send_from_directory(app.config['OUTPUT_FOLDER'], filename)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)