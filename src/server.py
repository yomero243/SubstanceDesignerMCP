from mcp.server.fastmcp import FastMCP
from generators import generate_noise_texture, generate_cloud_texture, image_to_base64

# Create an MCP server
mcp = FastMCP("TextureGenerator")

@mcp.tool()
def generate_noise(width: int, height: int, scale: float = 100.0, seed: int = None) -> str:
    """
    Generates a noise pattern texture (OpenSimplex).
    
    Args:
        width: Width of the texture image in pixels.
        height: Height of the texture image in pixels.
        scale: Scale of the noise frequency (higher value = zoomed in / larger features).
        seed: Random seed for reproducible noise. If None, random seed is used.
        
    Returns:
        A base64 encoded PNG string of the generated texture.
    """
    img = generate_noise_texture(width, height, scale, seed)
    return image_to_base64(img)

@mcp.tool()
def generate_cloud(width: int, height: int, scale: float = 100.0, octaves: int = 6, persistence: float = 0.5, lacunarity: float = 2.0, seed: int = None) -> str:
    """
    Generates a cloud pattern texture using fractal Brownian motion.
    
    Args:
        width: Width of the texture image in pixels.
        height: Height of the texture image in pixels.
        scale: Scale of the base noise frequency.
        octaves: Number of layers of noise to combine (more octaves = more detail).
        persistence: How much amplitude decreases each octave (0.0 to 1.0).
        lacunarity: How much frequency increases each octave (typically > 1.0).
        seed: Random seed for reproducible noise.
        
    Returns:
        A base64 encoded PNG string of the generated texture.
    """
    img = generate_cloud_texture(width, height, scale, octaves, persistence, lacunarity, seed)
    return image_to_base64(img)

if __name__ == "__main__":
    mcp.run()
