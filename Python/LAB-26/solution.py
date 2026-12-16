
import numpy as np

print("===================================")
print("       IMAGE DATA PROCESSING TOOL")
print("===================================")

# Step 1: Create a 4x4 pixel grid
pixel_grid = np.arange(10, 170, 10).reshape(4, 4)

print("\n--- 1. Original 4x4 Pixel Grid ---")
print(pixel_grid)

print("Shape:", pixel_grid.shape)
print("Dimensions:", pixel_grid.ndim)

# Step 2: Access individual pixels
print("\n--- 2. Pixel Indexing ---")

print("Top-left pixel [0, 0]:", pixel_grid[0, 0])
print("Bottom-right pixel [-1, -1]:", pixel_grid[-1, -1])

row_index = int(input("Enter row index (0-3): "))
col_index = int(input("Enter column index (0-3): "))

if 0 <= row_index < 4 and 0 <= col_index < 4:
    print("Pixel at (", row_index, ",", col_index, "):",
          pixel_grid[row_index, col_index])
else:
    print("Invalid row or column index!")

# Step 3: Extract a complete column
column_index = int(input("Enter column index (0-3) to extract: "))

if 0 <= column_index < 4:
    column_pixels = pixel_grid[:, column_index]
    print("Column", column_index, "pixels:", column_pixels)
else:
    print("Invalid column index!")

# Step 4: Crop the top-left 2x2 region
print("\n--- 3. Slicing & Cropping ---")

cropped_region = pixel_grid[0:2, 0:2].copy()

print("Cropped Top-Left 2x2 Region:")
print(cropped_region)

brightness = int(input("Enter brightness value to add: "))

# Increase brightness of cropped region
brightened_crop = cropped_region + brightness

print("Brightened Crop:")
print(brightened_crop)

print("Original Image Still Unchanged:")
print(pixel_grid)

# Step 5: Reshape, transpose and flatten
print("\n--- 4. Reshaping & Orientation ---")

reshaped = pixel_grid.reshape(2, 8)

print("Reshaped (2x8):")
print(reshaped)

transposed = reshaped.T

print("Transposed (8x2):")
print(transposed)

flattened = pixel_grid.flatten()

print("Flattened Image:", flattened)
print("Flattened Shape:", flattened.shape)

print("===================================")
