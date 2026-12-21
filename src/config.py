"""Configuration management for the application."""

from pathlib import Path
import os

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
ARTIFACTS_DIR = PROJECT_ROOT / "artifacts"
DATA_DIR = PROJECT_ROOT / "data"

# Model configuration
MODEL_DIR = ARTIFACTS_DIR
MODEL_NAME = "jet_fault_model_xgboost.pkl"
METADATA_NAME = "feature_metadata.pkl"

# API configuration
API_HOST = os.getenv("API_HOST", "0.0.0.0")
API_PORT = int(os.getenv("API_PORT", 8000))
API_WORKERS = int(os.getenv("API_WORKERS", 4))

# Logging configuration
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
LOG_DIR = PROJECT_ROOT / "logs"
LOG_DIR.mkdir(exist_ok=True)

# Feature configuration
REQUIRED_FEATURES = [
    'Vibration_Amplitude',
    'RMS_Vibration',
    'Vibration_Frequency',
    'Surface_Temperature',
    'Exhaust_Temperature',
    'Acoustic_dB',
    'Acoustic_Frequency',
    'Intake_Pressure',
    'Exhaust_Pressure',
    'Frequency_Band_Energy',
    'Amplitude_Mean'
]

# Class labels
CLASS_LABELS = {
    0: "Healthy",
    1: "Faulty",
    2: "Critical"
}

CLASS_COLORS = {
    0: "#2ecc71",  # Green
    1: "#f39c12",  # Orange
    2: "#e74c3c"   # Red
}

# Model performance metrics
MODEL_METADATA = {
    "accuracy": 0.912,
    "macro_f1": 0.84,
    "cv_score": 0.835,
    "cv_std": 0.012,
    "training_samples": 10000,
    "features": len(REQUIRED_FEATURES)
}
