import numpy as np
from PIL import Image
import opensimplex
import base64
from io import BytesIO

def generate_noise_texture(width: int, height: int, scale: float = 100.0, seed: int = None) -> Image.Image:
    """
    Generates a noise texture using OpenSimplex noise.
    """
    if seed is not None:
        opensimplex.seed(seed)
    
    # Generate coordinate grids
    x = np.linspace(0, width/scale, width)
    y = np.linspace(0, height/scale, height)
    xv, yv = np.meshgrid(x, y)
    
    # Generate noise using opensimplex.noise2array is much faster if available, 
    # but the basic opensimplex library might not have it exposed directly in a vectorized way easily 
    # that matches the old 'noise' library API. 
    # Let's use a loop for now or check if there's a vectorized way. 
    # OpenSimplex (by lmas) is pure python, might be slow for large images.
    # OpenSimplex has a noise2 function.
    
    # Let's optimize with list comprehension or map if possible, but nested loops are clear.
    # For better performance we can use the C-based api if available, but let's stick to simple first.
    
    # Actually, opensimplex Python library: 
    # tmp = opensimplex.OpenSimplex(seed=seed if seed else 0)
    # val = tmp.noise2(x, y)
    
    tmp = opensimplex.OpenSimplex(seed=seed if seed else 0)
    
    # Vectorized approach is harder without a library that supports it directly on numpy arrays.
    # Let's stick to a simple loop for now, optimizing later if needed.
    
    world = np.zeros((height, width))
    for i in range(height):
        for j in range(width):
            world[i][j] = tmp.noise2(j / scale, i / scale)

    # Normalize from [-1, 1] to [0, 255]
    min_val = world.min()
    max_val = world.max()
    if max_val == min_val:
        norm_world = np.zeros_like(world)
    else:
        norm_world = (world - min_val) / (max_val - min_val) * 255
    
    # Convert to image
    img = Image.fromarray(np.uint8(norm_world), mode='L')
    return img

def generate_cloud_texture(width: int, height: int, scale: float = 100.0, octaves: int = 6, persistence: float = 0.5, lacunarity: float = 2.0, seed: int = None) -> Image.Image:
    """
    Generates a cloud-like texture using fractal Brownian motion (fBm) with OpenSimplex.
    """
    if seed is not None:
        opensimplex.seed(seed)
    
    tmp = opensimplex.OpenSimplex(seed=seed if seed else 0)
    world = np.zeros((height, width))
    
    for i in range(height):
        for j in range(width):
            amplitude = 1.0
            frequency = 1.0
            noise_val = 0.0
            max_val = 0.0
            
            for _ in range(octaves):
                noise_val += tmp.noise2(j / scale * frequency, i / scale * frequency) * amplitude
                max_val += amplitude
                amplitude *= persistence
                frequency *= lacunarity
            
            world[i][j] = noise_val

    # Normalize
    min_val = world.min()
    max_val = world.max()
    if max_val == min_val:
        norm_world = np.zeros_like(world)
    else:
        norm_world = (world - min_val) / (max_val - min_val) * 255

    return Image.fromarray(np.uint8(norm_world), mode='L')

def image_to_base64(image: Image.Image, format: str = "PNG") -> str:
    """
    Converts a PIL Image to a base64 string.
    """
    buffered = BytesIO()
    image.save(buffered, format=format)
    return base64.b64encode(buffered.getvalue()).decode("utf-8")
