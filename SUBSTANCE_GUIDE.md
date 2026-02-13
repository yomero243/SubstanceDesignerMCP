# Substance 3D Designer Integration Guide

To execute the texture generators within Substance 3D Designer (SD), you must configure the SD Python environment.

## Step 1: Locate Substance Designer's Python Interpreter

Substance Designer utilizes an embedded Python interpreter. You must identify its location to install the required libraries (`numpy`, `Pillow`, `opensimplex`).

1.  Open Substance Designer.
2.  Navigate to `Help` > `About`.
3.  Note the installation path or Python version usage.
4.  Alternatively, open the Python Console in SD (`Windows` > `Python Editor`) and execute:
    ```python
    import sys
    print(sys.executable)
    ```
    This will output the path to the Python executable used by SD.

## Step 2: Install Dependencies

Once you have the executable path (e.g., `C:\Program Files\Adobe\Substance 3D Designer\python.exe`), open a **Windows Terminal (PowerShell)** as Administrator and facilitate the installation.

Execute the following command:

```powershell
# Replace the path with the one obtained in Step 1
& "C:\Path\To\Substance\python.exe" -m pip install numpy Pillow opensimplex
```

> **Note**: If `pip` is not installed in the SD Python environment, you may need to install it first or manually adjust the `PYTHONPATH`. Modern versions of SD typically include `pip`.

## Step 3: Execute the Generator Script

1.  Open Substance Designer.
2.  Open the **Python Editor** (`Windows` > `Python Editor`).
3.  Open the script `src/substance_script.py`.
    (`File` > `Open`... navigate to `c:\Users\yo_me\SubstanceDesignerMCP\src\substance_script.py`)
4.  **IMPORTANT**: Verify the `PROJECT_SRC_PATH` variable in the script points to your `src` directory.
5.  Click the **Play** (Execute) button.

## Script Functionality

- Generates a **Noise** texture and a **Cloud** texture.
- Temporarily saves them as PNG files.
- Utilizes the Substance API (`sd.tools.io.importImage`) to automatically import them into your active Package as **Resources**.
- The resources should appear in the **Explorer** panel, ready for usage in your graph.

## Capabilities

This system enables:
1.  **Automation**: Batch generation of texture variants by iterating over seed values.
2.  **Reproducibility**: Deterministic generation using fixed seeds.
3.  **Extensibility**: The codebase can be extended to support:
    - Brick/Tile patterns.
    - Grunge/Dirt maps.
    - AI-based texture generation (e.g., integrating PyTorch/Stable Diffusion, subject to environment compatibility).
