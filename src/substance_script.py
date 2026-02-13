import os
import sys

# Add the src directory to sys.path so we can import our generators
# IMPORTANT: Adjust this path to where your project is located
PROJECT_SRC_PATH = r"C:\Users\***\SubstanceDesignerMCP\src"
if PROJECT_SRC_PATH not in sys.path:
    sys.path.append(PROJECT_SRC_PATH)

try:
    import sd
    from sd.api.sdresourcebitmap import SDResourceBitmap
except ImportError:
    print("Error: This script is intended to be executed within the Substance 3D Designer Python environment.")

try:
    from generators import generate_noise_texture, generate_cloud_texture
except ImportError as e:
    print(f"Import Error: {e}")
    print("Ensure that 'numpy', 'Pillow', and 'opensimplex' are installed in Substance Designer's Python environment.")
    print(f"Verify that PROJECT_SRC_PATH is correctly set to: {PROJECT_SRC_PATH}")

def create_texture_resource(package, name, texture_func, **kwargs):
    """
    Generates a texture using the provided function and imports it as a resource into the specified package.
    
    Args:
        package: The Substance Designer package to import the resource into.
        name: The identifier name for the new resource.
        texture_func: The generation function to call.
        **kwargs: Arguments to pass to the generation function.
    """
    print(f"Generating texture: {name}...")
    img = texture_func(**kwargs)
    
    # Substance API typically requires a file path for import.
    # Saving to a temporary file ensures compatibility and reliability.
    temp_path = os.path.join(os.path.expanduser("~"), f"temp_{name}.png")
    img.save(temp_path)
    
    # Import the resource into the package
    resource = sd.tools.io.importImage(file_path=temp_path, package=package)
    if resource:
        resource.setIdentifier(name)
        print(f"Success: Imported {name} into package {package.getIdentifier()}")
    else:
        print(f"Error: Failed to import {name}")
    
    # Cleanup temporary file
    try:
        os.remove(temp_path)
    except OSError as e:
        print(f"Warning: Could not remove temporary file {temp_path}. Error: {e}")

def main():
    ctx = sd.getContext()
    app = ctx.getSDApplication()
    pkg_mgr = app.getPackageMgr()
    
    # Retrieve the currently active package or create a new one if none exists
    packages = pkg_mgr.getUserPackages()
    package = packages[0] if packages else pkg_mgr.createPackage(sd.api.sdpackage.SDPackage)
    
    if not package:
        print("Error: No package available to import resources into.")
        return

    # Generate Noise Texture
    create_texture_resource(
        package, 
        "generated_noise", 
        generate_noise_texture, 
        width=1024, height=1024, scale=50.0
    )

    # Generate Cloud Texture
    create_texture_resource(
        package, 
        "generated_cloud", 
        generate_cloud_texture, 
        width=1024, height=1024, scale=50.0, octaves=8
    )

if __name__ == "__main__":
    main()
