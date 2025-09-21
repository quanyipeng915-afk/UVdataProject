import cv2
import numpy as np

def apply_pixel_art_effect(image, pixel_size=8):
    """
    Convert an image to pixel art style
    
    Args:
        image: OpenCV image
        pixel_size: Size of each pixel block
    """
    # Get image dimensions
    height, width = image.shape[:2]
    
    # Calculate new dimensions
    small_height = height // pixel_size
    small_width = width // pixel_size
    
    # Resize down
    temp = cv2.resize(image, (small_width, small_height), interpolation=cv2.INTER_LINEAR)
    
    # Resize back up
    pixel_art = cv2.resize(temp, (width, height), interpolation=cv2.INTER_NEAREST)
    
    return pixel_art

def create_color_palette(base_color, num_shades=5):
    """
    Create a palette of colors based on a base color
    
    Args:
        base_color: Tuple of (R, G, B)
        num_shades: Number of shades to generate
    """
    palette = []
    hsv_color = cv2.cvtColor(np.uint8([[base_color]]), cv2.COLOR_RGB2HSV)[0][0]
    
    for i in range(num_shades):
        # Adjust value (brightness)
        value = max(20, min(255, hsv_color[2] * (1.0 - (i / (num_shades - 1)) * 0.6)))
        new_hsv = np.uint8([[[hsv_color[0], hsv_color[1], value]]])
        new_rgb = cv2.cvtColor(new_hsv, cv2.COLOR_HSV2RGB)[0][0]
        palette.append(tuple(new_rgb))
    
    return palette
