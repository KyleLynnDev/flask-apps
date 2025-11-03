# image_processing.py - Functions for processing images with Pillow

from PIL import Image, ImageOps
import random
import os
import io
import base64

def get_image_paths():
    """Returns a list of three image paths from the static/images directory."""
    base_path = "static/images"
    image_files = ["fish1.jpg", "fish2.jpg", "fish3.jpg"]  # Using NAP.png twice since we only have 2 images
    return [os.path.join(base_path, img) for img in image_files]

def load_images():
    """Loads three PIL Image objects from the static/images directory."""
    image_paths = get_image_paths()
    images = []
    for path in image_paths:
        try:
            img = Image.open(path)
            images.append(img)
        except Exception as e:
            print(f"Error loading image {path}: {e}")
    return images

def create_negative(image):
    """Creates a negative (inverted) version of the image."""
    return ImageOps.invert(image.convert('RGB'))

def get_random_negative():
    """
    Loads three images, randomly selects one, creates its negative,
    and returns the negative image along with the index of the selected image.
    """
    images = load_images()
    
    if not images:
        return None, -1
    
    # Randomly select one image
    selected_index = random.randint(0, len(images) - 1)
    selected_image = images[selected_index]
    
    # Create negative of the selected image
    negative_image = create_negative(selected_image)
    
    return negative_image, selected_index

def image_to_base64(image):
    """Converts a PIL Image to a base64 encoded string for embedding in HTML."""
    buffered = io.BytesIO()
    image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    return f"data:image/png;base64,{img_str}"
