import os
import numpy as np
from PIL import Image
from preprocessing import load_mri_images

os.makedirs("dataset/Alzheimer", exist_ok=True)

sample_image = Image.new("RGB", (128, 128), color="gray")
sample_image.save("dataset/Alzheimer/sample.png")

images, labels = load_mri_images("dataset")

print("Images shape:", images.shape)
print("Labels:", labels)
print("Preprocessing test completed successfully!")
