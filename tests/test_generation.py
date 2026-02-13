import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '../src'))

from generators import generate_noise_texture, generate_cloud_texture
import base64
from io import BytesIO

def test_noise_generation():
    print("Testing noise generation...")
    img = generate_noise_texture(512, 512, scale=50.0, seed=42)
    assert img.size == (512, 512)
    img.save("test_noise.png")
    print("Noise texture saved to test_noise.png")

def test_cloud_generation():
    print("Testing cloud generation...")
    img = generate_cloud_texture(512, 512, scale=50.0, octaves=4, seed=42)
    assert img.size == (512, 512)
    img.save("test_cloud.png")
    print("Cloud texture saved to test_cloud.png")

if __name__ == "__main__":
    test_noise_generation()
    test_cloud_generation()
    print("All tests passed!")
