# src/data_preparation/eda.py
import os
import pandas as pd

def check_dataset_size(base_path="data"):
    datasets = {}
    for dataset in ["ISIC2018", "HAM10000"]:
        dataset_path = os.path.join(base_path, dataset)
        if not os.path.exists(dataset_path):
            print(f"Dataset {dataset} not found in {base_path}")
            continue

        if dataset == "ISIC2018":
            img_count = len(os.listdir(os.path.join(dataset_path, "images")))
            mask_count = len(os.listdir(os.path.join(dataset_path, "masks")))
            datasets["ISIC2018"] = {"images": img_count, "masks": mask_count}

        if dataset == "HAM10000":
            img_count = len(os.listdir(os.path.join(dataset_path, "images")))
            meta_file = os.path.join(dataset_path, "HAM10000_metadata.csv")
            meta = pd.read_csv(meta_file) if os.path.exists(meta_file) else None
            class_dist = meta["dx"].value_counts().to_dict() if meta is not None else {}
            datasets["HAM10000"] = {"images": img_count, "class_distribution": class_dist}

    return datasets
