# Skin Disease Detection and Segmentation

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%20%7C%203.11-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img alt="PyTorch" src="https://img.shields.io/badge/PyTorch-2.x-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white" />
  <img alt="CUDA" src="https://img.shields.io/badge/CUDA-Enabled-76B900?style=for-the-badge&logo=nvidia&logoColor=white" />
  <img alt="OpenCV" src="https://img.shields.io/badge/OpenCV-4.x-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white" />
  <img alt="Jupyter" src="https://img.shields.io/badge/Jupyter-Notebook-F37626?style=for-the-badge&logo=jupyter&logoColor=white" />
  <img alt="License" src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" />
</p>

This repository contains a PyTorch-based skin lesion analysis project focused on medical image understanding. It is primarily a notebook-based research project for:

- Skin lesion segmentation using HAM10000 and ISIC2018 datasets
- Skin disease classification using a local augmented dataset and EfficientNet-B4
- Exploratory data analysis (EDA), visualization, and preprocessing workflows

This repo is intentionally lightweight: it stores notebooks, documentation, and project config, while large datasets and trained model artifacts remain local and are excluded from Git.

## Project overview

The project currently includes:

- `data/HAM10000/` — HAM10000 lesion images and related metadata
- `data/ISIC2018/` — ISIC2018 image/mask train/validation/test splits
- `data/external/augmented_dataset/` — augmented training data used by classification experiments
- `notebooks/HAM10000/` — HAM10000 segmentation experiments
- `notebooks/ISIC2018/` — ISIC2018 EDA and segmentation workflows
- `notebooks/ISIC19_12/` — EfficientNet-B4 classification experiments
- `outputs/` — model output artifacts such as predictions, plots, checkpoints, and TensorBoard logs

There is no application source package in this repo; the work is organized as notebooks and local data folders.

## Important: large assets are not committed to Git

This project depends on very large image datasets and trained weights. Because the folder is large (roughly 8GB or more), the repository intentionally does not track:

- `data/`
- `outputs/`
- `notebooks/**/models/`
- `.venv/`
- large model files such as `.pth`, `.pt`, `.onnx`, `.zip`, etc.

Instead, download and prepare them locally after cloning the repository.

## Repository structure

```text
SkinDisease_Project/
├── .gitignore
├── README.md
├── data/
│   ├── HAM10000/
│   ├── ISIC2018/
│   └── external/
├── notebooks/
│   ├── HAM10000/
│   ├── ISIC2018/
│   └── ISIC19_12/
├── outputs/
├── .venv/   # local virtual environment (ignored by git)
└── .ipynb_checkpoints/  # temporary Jupyter state (ignored by git)
```

## Requirements

Recommended setup:

- Python 3.10 or 3.11
- CUDA-enabled GPU strongly recommended for model training
- Internet access to download datasets and model assets

## Local setup

Clone the repository:

```bash
git clone <your-github-repo-url>
cd SkinDisease_Project
```

Create and activate a virtual environment:

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required Python packages:

```bash
python -m pip install --upgrade pip
pip install torch torchvision torchaudio opencv-python matplotlib pandas scikit-learn tqdm albumentations jupyter notebook
```

If you use a different environment or custom CUDA version, install the PyTorch build that matches your system from the official PyTorch website.

## Download the required datasets

Download the raw data into the project-local folders before running the notebooks.

### 1) HAM10000

This project expects the HAM10000 image set and metadata under:

```text
data/HAM10000/
```

Typical structure:

```text
data/HAM10000/
├── images/
├── masks/
├── HAM10000_metadata.csv
└── ...
```

You can obtain HAM10000 from the official source used by the medical imaging community (for example the ISIC/HAM10000 dataset archive and metadata release). Place the dataset files in the `data/HAM10000/` directory exactly as expected by the notebooks.

### 2) ISIC2018

The segmentation workflow expects the ISIC2018 data split following this pattern:

```text
data/ISIC2018/
├── images_train/
├── images_val/
├── images_test/
├── masks_train/
├── masks_val/
├── masks_test/
└── ...
```

Download the ISIC2018 challenge images and masks from the official ISIC challenge resources and place each split into the corresponding folder.

### 3) Augmented classification dataset

The EfficientNet-B4 classification notebooks reference:

```text
data/external/augmented_dataset/
```

This is a processed local dataset used for training/evaluation. If it is not already present in your environment, regenerate it from the original lesion dataset or download the augmented version from the same project source used during training.

### 4) Trained model weights

Model checkpoints and inference files are expected under paths such as:

```text
notebooks/HAM10000/models/
notebooks/ISIC19_12/models/
```

The notebooks in this repo write model outputs there. Keep these directories local and do not add them to Git.

## Running the notebooks

Open the notebooks in Jupyter Lab or VS Code:

```bash
jupyter lab
```

Then browse to:

- `notebooks/HAM10000/HAM10000_Segmentation.ipynb`
- `notebooks/ISIC2018/ISIC2018_FULL.ipynb`
- `notebooks/ISIC19_12/EfficientNetB4_Classification.ipynb`

Before running them, ensure that the required dataset and model directories exist locally.

## Usage notes

- The notebooks use absolute paths in some cells (for example `D:/SkinDisease_Project/...`). If you clone the project into a different folder, update those path variables before executing notebook cells.
- For portability, prefer converting those paths to relative paths or environment variables in your local copy.
- Some training runs produce large output files in `outputs/` and `notebooks/**/models/`; these should remain local and excluded from version control.


## Suggested project conventions

For a cleaner Git workflow, keep the following datasets and generated files local and out of GitHub:

- `data/`
- `outputs/`
- `notebooks/**/models/`
- `*.zip`, `*.pth`, `*.pt`, `*.onnx`, `*.ckpt`
- any intermediate training artifacts or cached results

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.

## Contact / next steps

If you want to publish this project publicly on GitHub, the recommended next steps are:

1. Create a GitHub repository
2. Add the remote URL
3. Commit the repo code and docs
4. Upload only code, notebooks, and documentation; keep datasets/models local
5. Optionally add a `requirements.txt` or environment file for reproducibility
