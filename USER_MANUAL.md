# WIFI CSI Based HAR - User Manual

This manual provides a comprehensive guide on setting up, running, and understanding the Wi-Fi Channel State Information (CSI) based Human Activity Recognition (HAR) project.

---

## 1. System Overview
The project leverages Wi-Fi CSI data to detect human activities (walking, sitting, standing, lying, getting up, getting down) without needing cameras, preserving privacy.

The pipeline consists of:
1. **Data Collection (Router):** Custom firmware on a router sends and receives packets to extract CSI data.
2. **Data Retrieval (PC):** A Python UDP server receives the CSI data from the router and visualizes/saves it.
3. **Model Training (PC):** An LSTM neural network processes the CSI amplitudes and phases to classify the activity.

---

## 2. Environment Setup

### Prerequisites
- Python 3.10+
- Wi-Fi Router (TP-Link TL-WDR4300 or similar with Atheros CSI Tool installed) for live data.

### Installation
Clone the repository and install the dependencies in a virtual environment:

```bash
git clone https://github.com/thrilokmanjunath/WIFI_CSI_based_HAR.git
cd WIFI_CSI_based_HAR
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

---

## 3. Dataset Configuration

### Downloading the Dataset
If you don't have live router hardware, you can use the pre-collected dataset:
1. Download the dataset from [Figshare](https://doi.org/10.6084/m9.figshare.14386892.v1).
2. Extract the `dataset.zip` into the root of this project folder, ensuring the structure looks like this:
   ```text
   WIFI_CSI_based_HAR/
   ├── dataset/
   │   ├── bedroom_lviv/
   │   ├── parents_home/
   │   └── vitalnia_lviv/
   ```

### Configuring Dataset Paths
The `model/dataset.py` is configured to look for the dataset in the `dataset/` folder by default. You can override this using the `DATASET_FOLDER` environment variable:
```bash
export DATASET_FOLDER="/path/to/your/custom/dataset"
```

---

## 4. Running the Project

### A. Live Data Retrieval & Visualization
To capture and visualize live data from the router:
1. Ensure the router is sending UDP packets to your computer's IP address.
2. Run the visualization server:
   ```bash
   cd data_retrieval
   python run_visualization_server.py
   ```

### B. Training the Neural Network
To train the LSTM model on the downloaded dataset:
1. Navigate to the model directory:
   ```bash
   cd model
   ```
2. Start the training script:
   ```bash
   python train_lstm.py
   ```
   *Note: This will automatically load the CSV files, apply Hampel filtering and PCA to denoise the data, and begin training the PyTorch model across epochs. You will see the loss and accuracy metrics printed to the console.*

### C. Testing and Integration
To verify that the code imports and integrations are working properly without doing a full training run, execute the unit tests:
```bash
python tests/test_imports.py
```

---

## 5. Repository Structure
- `router/`: C code for the Atheros-equipped routers to generate and extract CSI.
- `data_retrieval/`: PyQt6-based GUI for capturing and visualizing live UDP streams of CSI.
- `model/`: The PyTorch LSTM architecture, dataset loaders, preprocessing scripts (PCA, filtering), and Jupyter notebooks for exploratory data analysis.

## 6. Troubleshooting
- **PyQt6 Installation Fails:** If you are only running the model training, you can remove `PyQt6` and `pyqtgraph` from `requirements.txt`. They are only required for the live visualization server.
- **Missing Dataset Errors:** Ensure the folders (`bedroom_lviv`, `parents_home`, etc.) exist inside `dataset/`. The script expects CSV files inside numerically named subfolders.

---
**Original project:** [Retsediv/WIFI_CSI_based_HAR](https://github.com/Retsediv/WIFI_CSI_based_HAR) by Andrii Zhuravchak  
**This copy and manual maintained by:** [thrilokmanjunath](https://github.com/thrilokmanjunath)
