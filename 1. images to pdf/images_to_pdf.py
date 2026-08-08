from PIL import Image
import os

# Folder containing images
input_folder = "/Users/olc/images"
output_file = f"{input_folder}/Merged_Document.pdf"


# Get all image files
image_files = sorted([
    f for f in os.listdir(input_folder)
    if f.lower().endswith((".png", ".jpg", ".jpeg"))
])

if not image_files:
    print("No images found!")
    exit()

# Open images and convert to RGB
images = [
    Image.open(os.path.join(input_folder, file)).convert("RGB")
    for file in image_files
]

# Save as PDF
images[0].save(
    "Merged_Document.pdf",
    save_all=True,
    append_images=images[1:]
)

print("PDF created successfully!")

"""
pip install Pillow
"""