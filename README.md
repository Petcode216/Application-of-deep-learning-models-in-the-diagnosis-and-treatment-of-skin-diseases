# Skin Disease Detection and Segmentation

This repository contains a PyTorch-based skin lesion analysis project focused on medical image understanding. The project includes experiments and notebooks for:

- Skin lesion segmentation using HAM10000 and ISIC2018 datasets
- Skin disease classification using the ISIC 2019/2020-style augmented dataset and EfficientNet-B4
- Exploratory data analysis (EDA), visualization, and preprocessing utilities

The codebase is organized around notebooks and a small support package under `src/`.

## Project overview

The project currently includes:

- `data/HAM10000/` — HAM10000 lesion images and related metadata
- `data/ISIC2018/` — ISIC2018 image/mask train/validation/test splits
- `data/external/augmented_dataset/` — augmented training data used by classification experiments
- `notebooks/HAM10000/` — HAM10000 segmentation experiments
- `notebooks/ISIC2018/` — ISIC2018 EDA and segmentation workflows
- `notebooks/ISIC19_12/` — EfficientNet-B4 classification experiments
- `src/ISIC2018/data_preparation/` — dataset inspection and visualization helpers
- `outputs/` — model output artifacts such as predictions, plots, checkpoints, and TensorBoard logs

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
├── src/
│   └── ISIC2018/
│       └── data_preparation/
└── .venv/   # local virtual environment (ignored by git)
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

## Git workflow

This repository is intended to track only code, notebooks, documentation, and small configuration files. Large datasets and trained model artifacts are intentionally omitted via `.gitignore`.

When you are ready to commit and push:

```bash
git status
git add .
git commit -m "Initial project setup"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```

## Suggested project conventions

For a cleaner Git workflow, keep the following datasets local and out of GitHub:

- `data/`
- `outputs/`
- `notebooks/**/models/`
- any `*.zip`, `*.pth`, `*.pt`, `*.onnx`, `*.ckpt` artifacts

## License

This project does not currently include a formal license file. Add one if you intend to publish the repository publicly.

## Contact / next steps

If you want to publish this project publicly on GitHub, the recommended next steps are:

1. Create a GitHub repository
2. Add the remote URL
3. Commit the repo code and docs
4. Upload only code, notebooks, and documentation; keep datasets/models local
5. Optionally add a `requirements.txt` or environment file for reproducibility
