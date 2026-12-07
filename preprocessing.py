
import os
import numpy as np
from PIL import Image

def load_mri_images(folder_path, image_size=(128, 128)):
    images = []
    labels = []

    for label in os.listdir(folder_path):
        label_path = os.path.join(folder_path, label)

        if not os.path.isdir(label_path):
            continue

        for filename in os.listdir(label_path):
            file_path = os.path.join(label_path, filename)

            try:
                image = Image.open(file_path).convert("RGB")
                image = image.resize(image_size)

                images.append(np.array(image) / 255.0)
                labels.append(label)

            except Exception:
                print("Could not load:", filename)

    return np.array(images), np.array(labels)


# Example:
# images, labels = load_mri_images("dataset")
# print("Images shape:", images.shape)
# print("Labels shape:", labels.shape)
