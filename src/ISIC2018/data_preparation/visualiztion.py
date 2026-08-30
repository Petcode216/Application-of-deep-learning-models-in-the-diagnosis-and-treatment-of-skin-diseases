# src/data_preparation/visualization.py
import os
import random
import matplotlib.pyplot as plt
import pandas as pd
import cv2

def visualize_isic2018_samples(base_path="data/ISIC2018", n=3):
    img_dir = os.path.join(base_path, "images")
    mask_dir = os.path.join(base_path, "masks")

    sample_imgs = random.sample(os.listdir(img_dir), n)

    for img_name in sample_imgs:
        img_path = os.path.join(img_dir, img_name)
        mask_path = os.path.join(mask_dir, img_name.replace(".jpg", "_segmentation.png"))

        image = cv2.cvtColor(cv2.imread(img_path), cv2.COLOR_BGR2RGB)
        mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)

        fig, axs = plt.subplots(1, 2, figsize=(8, 4))
        axs[0].imshow(image)
        axs[0].set_title("Image")
        axs[0].axis("off")
        axs[1].imshow(mask, cmap="gray")
        axs[1].set_title("Mask")
        axs[1].axis("off")
        plt.show()

def plot_ham10000_distribution(meta_path="data/HAM10000/HAM10000_metadata.csv"):
    meta = pd.read_csv(meta_path)
    ax = meta["dx"].value_counts().plot(kind="bar", figsize=(8,4), color="skyblue")
    ax.set_title("HAM10000 Class Distribution")
    ax.set_xlabel("Class")
    ax.set_ylabel("Count")
    plt.show()
