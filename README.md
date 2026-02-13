# Texture Generation MCP Server

This is a Model Context Protocol (MCP) server written in Python that provides tools for procedural generation of noise and cloud textures.

## Features

- **Noise Generation**: Creates smooth noise textures using OpenSimplex.
- **Cloud Generation**: Creates cloud-like textures using fractal Brownian motion (fBm).
- **Base64 Output**: Images are returned as base64-encoded strings (PNG), ready for consumption by MCP clients.
- **Substance Designer Integration**: Includes scripts for direct execution within Adobe Substance 3D Designer.

## Requirements

- Python 3.10+
- Dependencies listed in `pyproject.toml`:
    - `mcp`
    - `numpy`
    - `Pillow`
    - `opensimplex`

## Installation

1.  Ensure Python is installed.
2.  Install dependencies:
    ```bash
    pip install .
    ```
    Or for development:
    ```bash
    pip install mcp numpy Pillow opensimplex
    ```

## Usage

To run the MCP server:

```bash
python src/server.py
```

The server uses `stdio` for communication and is intended to be executed by an MCP client (such as Claude Desktop or a VS Code extension).

### Available Tools

#### `generate_noise`
Generates a simple noise texture.
- `width` (int): Image width.
- `height` (int): Image height.
- `scale` (float): Noise scale (default 100.0).
- `seed` (int, optional): Seed for random generation.

#### `generate_cloud`
Generates a complex cloud-like texture.
- `width`, `height`, `scale`, `seed`: Same as above.
- `octaves` (int): Number of detail layers (default 6).
- `persistence` (float): Amplitude decay per octave (default 0.5).
- `lacunarity` (float): Frequency growth per octave (default 2.0).

## Substance 3D Designer Integration

See [SUBSTANCE_GUIDE.md](SUBSTANCE_GUIDE.md) for detailed instructions on running these generators directly inside Substance Designer.
