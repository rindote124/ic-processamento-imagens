# Skin Lesion Fluorescence Image Processing (`ic-processamento-imagens`)

> **Status:** ✅ Completed Undergraduate Research (*Iniciação Científica*, Sep 2025 – Jul 2026)  
> **Institution:** São Carlos Institute of Physics, University of São Paulo (**IFSC-USP**)  
> **Advisor:** Prof. Dr. **Sebastião Pratavieira** (*Biophotonics / Prata Biophotonics Lab, IFSC-USP*)

## 📌 Overview

Undergraduate research project focused on **digital image processing, thresholding/segmentation, and handcrafted feature extraction** (morphological, texture, and frequency-domain descriptors) for characterizing **Melanoma** and **Benign Nevus** skin lesions from smartphone-acquired widefield fluorescence images.

---

## 📜 Dataset Attribution & `CC BY 4.0` License Notice

All fluorescence skin lesion samples analyzed in this repository originate from the open-access **FLUO-SC** dataset:

- **Dataset (Mendeley Data):** Rocha, M. B., Krohling, R. A., Pratavieira, S., Frasson, P. H. L., Vieira, R., Geller, J. D., Stein, A. L. M., de Oliveira, F. S. S., Canuto, T. R. P., Vieira, L. de P., Rossoni, R., & Santos, M. C. S. (2024). *"FLUO-SC: a fluorescence image dataset of skin lesions collected from smartphones."* **Mendeley Data**, V1.  
  DOI: [`10.17632/s8n68jj678.1`](https://doi.org/10.17632/s8n68jj678.1) | URL: [https://data.mendeley.com/datasets/s8n68jj678/1](https://data.mendeley.com/datasets/s8n68jj678/1)
- **Associated Research Article:** Rocha, M. B., Pratavieira, S., Vieira, R. S., Geller, J. D., Stein, A. L. M., de Oliveira, F. S. S., Canuto, T. R. P., Vieira, L. de P., Rossoni, R., Santos, M. C. S., Frasson, P. H. L., & Krohling, R. A. (2025). *"Fluorescence images of skin lesions and automated diagnosis using convolutional neural networks."* **Photodiagnosis and Photodynamic Therapy**, 52, 104462.  
  DOI: [`10.1016/j.pdpdt.2024.104462`](https://doi.org/10.1016/j.pdpdt.2024.104462) | PMID: `39736369`
- **Dataset License:** [**Creative Commons Attribution 4.0 International (`CC BY 4.0`)**](https://creativecommons.org/licenses/by/4.0/)
- **Indication of Modifications (per `CC BY 4.0` Section 3(a)):** Raw dataset archives and clinical folders are **not** redistributed in this repository. Embedded notebook figures display **modified/derivative analytical visualizations** of selected `FLUO-SC` samples (e.g., `FLUO_MEL_9.jpg`, `FLUO_MEL_10.jpg`, and batch histograms), including grayscale conversion, Gaussian smoothing, multi-method thresholding grids, mask-guided bounding-box cropping, 2D Tukey windowing, `25×25` GLCM patch overlays, and 2D Fourier magnitude spectra. Use of this dataset does not imply endorsement by the original dataset authors.

---

## 🧬 Extracted Descriptors & Methods

1. **Preprocessing & Multi-Thresholding**
   - Mask-guided bounding-box cropping (tight crop & padded crop with `15%` margin) and `[0, 1]` intensity normalization
   - 2D separable **Tukey windowing** ($\alpha = 0.25$) to suppress boundary spectral leakage prior to Fourier analysis
   - Configurable Gaussian smoothing ($\sigma$) + automated comparison across **7 thresholding algorithms** (Otsu, Li, Yen, Isodata, Mean, Minimum, Triangle)
2. **Morphological / Shape Features**
   - **Asymmetry Index (AI):** Bi-axial folding area difference along principal inertia axes normalized by total lesion area
   - **Eccentricity:** Principal inertia-ellipse semi-axis ratio
   - **Border Irregularity (BI):** Normalized standard deviation of radial contour-to-centroid distances
   - **Fractal Dimension:** Contour geometric complexity estimated via morphological erosion and multi-scale box-counting
   - **Solidity:** Ratio of lesion area to its convex hull area
3. **Texture Features**
   - **Shannon Entropy:** Global 256-bin intensity heterogeneity inside the segmented lesion mask (in bits)
   - **GLCM (Gray-Level Co-occurrence Matrix):** Multi-angle (`0°`, `45°`, `90°`, `135°`) contrast, quantized 4-level multi-distance contrast, and `25×25` patch comparison (lesion vs. healthy skin) via dissimilarity and correlation
   - **LBP (Local Binary Patterns):** Circular micro-texture neighborhood distribution (`R = 3`, `P = 24`)
4. **Frequency-Domain Features**
   - **2D Fast Fourier Transform (`FFT2D`)** on Tukey-windowed lesion crops
   - **Non-Uniform Fast Fourier Transform (`FINUFFT`)** evaluated directly over irregular lesion mask coordinates, extracting **10 spectral descriptors**: low/mid/high frequency band energy, spectral centroid $(x, y)$, RMS frequency, spectral entropy, DC ratio, and $(x, y)$ spectral asymmetry

---

## 📊 Batch Experimental Summary (`FLUO-SC` Subset)

Descriptive statistics (`Mean ± Std`) extracted in batch across **`16` Melanoma (`FLUO_MEL_*`)** and **`130` Benign Nevus (`FLUO_NEV_*`)** segmented fluorescence images (see [`notebooks/02_extracao_features_melanoma_lote.ipynb`](./notebooks/02_extracao_features_melanoma_lote.ipynb) and [`notebooks/03_extracao_features_nevus_lote.ipynb`](./notebooks/03_extracao_features_nevus_lote.ipynb)):

| Descriptor | Melanoma (`n = 16`) | Benign Nevus (`n = 130`) | Physical / Geometric Interpretation |
| :--- | :---: | :---: | :--- |
| **Border Irregularity (BI)** | `0.2289 ± 0.1193` | `0.1992 ± 0.1211` | Radial contour variance (`0` = smooth circle; higher = jagged border) |
| **Box-Counting Fractal Dimension** | `1.1149 ± 0.0661` | `1.0746 ± 0.0778` | Contour geometric complexity (`[1, 2]`) |
| **Solidity** | `0.7792 ± 0.1786` | `0.6463 ± 0.3016` | Convex hull fill ratio (`1` = fully convex) |
| **Asymmetry Index (AI)** | `0.2886 ± 0.1693` | `0.4227 ± 0.2942` | Bi-axial reflectional area mismatch (`[0, 1]`) |
| **Eccentricity** | `0.6939 ± 0.2138` | — | Principal ellipse elongation (`0` = circle; `1` = line segment) |
| **Shannon Entropy (bits)** | `6.8881 ± 0.3200` | `6.8045 ± 0.4175` | Intra-lesion fluorescence intensity heterogeneity (`[0, 8]` bits) |
| **GLCM Contrast** | `141.25 ± 56.83` | `232.23 ± 197.66` | Local neighbor intensity variation across 4 orientations |
| **LBP Std (`R = 3, P = 24`)** | `0.0448 ± 0.0055` | `0.0518 ± 0.0085` | Dispersion of local micro-texture binary patterns |

---

## 📁 Repository Structure

```text
ic-processamento-imagens/
├── README.md
├── .gitignore
├── requirements.txt
├── notebooks/
│   ├── 01_preprocessamento_fft2d_extracao_features.ipynb  # Single-lesion crop, Tukey windowing, FFT2D & 8 shape/texture descriptors
│   ├── 02_extracao_features_melanoma_lote.ipynb           # Batch feature extraction & distributions across Melanoma samples (n = 16)
│   ├── 03_extracao_features_nevus_lote.ipynb              # Batch feature extraction & distributions across Benign Nevus samples (n = 130)
│   └── 04_extracao_features_nufft.ipynb                   # Non-uniform frequency-domain extraction (10 spectral descriptors via FINUFFT)
└── scripts/
    ├── comparativo_thresholds.py                          # Batch Gaussian smoothing + 7-method thresholding comparison grid
    ├── glcm_contraste_quantizado.py                       # Quantized 4-level GLCM multi-distance/angle contrast analysis
    └── glcm_patches_lesao_vs_saudavel.py                  # 25x25 patch comparison (lesion vs. healthy skin) via GLCM dissimilarity & correlation
```

## 🛠 Tech Stack

- **Language:** Python 3
- **Libraries:** `scikit-image`, `opencv-python` (`cv2`), `numpy`, `scipy`, `finufft`, `matplotlib`, `jupyter`

## 🚀 Getting Started

1. Clone the repository and install dependencies:
   ```bash
   git clone https://github.com/rindote124/ic-processamento-imagens.git
   cd ic-processamento-imagens
   python -m venv .venv
   # Windows (PowerShell):
   .\.venv\Scripts\Activate.ps1
   # Linux / macOS:
   # source .venv/bin/activate
   pip install -r requirements.txt
   ```
2. Download the open-access **FLUO-SC** dataset from [Mendeley Data (`10.17632/s8n68jj678.1`)](https://data.mendeley.com/datasets/s8n68jj678/1) and place the images and binary lesion masks under `./data/FLUO-SC/` (`MELANOMA/`, `MELANOMA_labels/`, `NEV/`, `NEV_labels/`), or adjust `IMG_PATH` / `IMG_FOLDER` at the top of the desired script.
3. Run standalone scripts or launch Jupyter:
   ```bash
   python scripts/comparativo_thresholds.py
   python scripts/glcm_contraste_quantizado.py
   python scripts/glcm_patches_lesao_vs_saudavel.py
   jupyter notebook notebooks/
   ```
