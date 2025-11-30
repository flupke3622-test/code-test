import tifffile
import json
from matplotlib import pyplot as plt
import numpy as np

# Step 1: Loading the Hyperspectral Image
image_path = r"./img_1.tiff"

# Check if file exists before trying to open (optional but good for debugging)
import os
if not os.path.exists(image_path):
    print(f"Warning: {image_path} not found. Please ensure the file exists.")
else:
    with tifffile.TiffFile(image_path) as tif:
        image_cube = tif.asarray().astype('float32')

    print(f"Image cube shape: {image_cube.shape}")

    # Step 2: Reading Wavelength Information from JSON
    json_file_path = r"./img_1.json"

    with open(json_file_path, "r") as f:
        json_data = json.load(f)

    wavelengths = []

    for band in json_data.get('BandsMetadata', []):
        if 'wavelength' in band:
            value = band['wavelength']
            if isinstance(value, str):
                value = value
            else:
                value = int(value)
            wavelengths.append(value)

    print(f"Wavelengths: {wavelengths}")

    # Step 3: Extracting RGB Bands
    # Assuming bands 2, 1, 0 correspond to R, G, B
    image_rgb = image_cube[:, :, [2, 1, 0]]
    print(f"RGB Image shape: {image_rgb.shape}")

    # Step 4: Displaying and Saving
    plt.figure()
    plt.imshow(image_rgb / 255)
    plt.title("RGB Image")
    # plt.show() # Blocking call, might want to comment out for automated runs

    plt.imsave("image_rgb.png", image_rgb.astype('uint8'))
    print("Saved image_rgb.png")
