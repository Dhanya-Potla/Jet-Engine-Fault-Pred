# Jet Engine Fault Detection 🚀

[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

**A production-ready machine learning system for predicting jet engine faults from sensor telemetry data.**

This project demonstrates end-to-end ML engineering: from data exploration and feature engineering to model training, evaluation, and deployment via REST API and interactive web interface.

## 🎯 Key Features

- **Multi-model ensemble**: XGBoost and Decision Tree classifiers with hyperparameter tuning
- **Imbalanced data handling**: SMOTE oversampling and class weighting strategies
- **Production API**: FastAPI backend with request validation and error handling
- **Interactive dashboard**: Streamlit UI for visualization and real-time predictions
- **Model interpretability**: Feature importance analysis and prediction confidence scores
- **Comprehensive validation**: 5-fold cross-validation, holdout metrics, and test coverage
- **Docker ready**: Containerized deployment for reproducibility

## 📊 Project Architecture

```
├── data/
│   └── engine_fault_detection_dataset.csv    # 10K samples, 11 features
├── notebooks/
│   └── Untitled.ipynb                         # Full EDA + modeling pipeline
├── src/
│   ├── api.py                                 # FastAPI application
│   ├── predictor.py                           # Model loading & inference
│   ├── utils.py                               # Shared utilities
│   └── config.py                              # Configuration management
├── artifacts/
│   ├── jet_fault_model_xgboost.pkl            # Trained XGBoost model
│   ├── jet_fault_model_decision_tree.pkl      # Trained Decision Tree model
│   └── feature_metadata.pkl                   # Feature schema & metadata
├── tests/
│   ├── test_predictor.py                      # Unit tests
│   └── test_api.py                            # API integration tests
├── app.py                                      # Streamlit dashboard
├── requirements.txt                            # Python dependencies
├── Dockerfile                                  # Container configuration
└── README.md                                   # This file
```

## 🔍 Dataset Overview

- **10,000 samples** across 3 engine conditions (Healthy, Faulty, Critical)
- **11 sensor features**: vibration, temperature, acoustic, pressure metrics
- **Class distribution**: Healthy (59.6%), Faulty (30.4%), Critical (10%)
- **Feature correlations**: Analyzed with heatmaps; some redundancy noted

| Feature | Type | Range | Business Relevance |
|---------|------|-------|-------------------|
| Vibration_Amplitude | Float | [0.5, 10.0] | Mechanical degradation |
| RMS_Vibration | Float | [0.5, 4.0] | Vibration energy |
| Surface_Temperature | Float | [60°C, 120°C] | Thermal stress |
| Acoustic_dB | Float | [70, 110] | Bearing wear indicator |

## 🚀 Quick Start

### 1. Environment Setup
```bash
# Using conda
conda create -n jetfault python=3.12 -y
conda activate jetfault

# Or use venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Interactive Dashboard
```bash
streamlit run app.py
```
- Open browser to `http://localhost:8501`
- Upload CSV with 11 sensor features
- View predictions, probabilities, and feature importance

### 4. Run REST API (Production)
```bash
python src/api.py
# API available at http://localhost:8000
# Docs at http://localhost:8000/docs
```

### 5. Run Tests
```bash
pytest tests/ -v --cov=src
```

## 🧠 Model Performance

### Best Model: XGBoost
- **Accuracy**: 91.2%
- **Macro F1-Score**: 0.84 (balances all classes)
- **CV Score** (5-fold): 0.835 ± 0.012

### Comparison
| Model | Accuracy | Macro F1 | Precision | Recall |
|-------|----------|----------|-----------|--------|
| XGBoost | 91.2% | 0.84 | 0.85 | 0.83 |
| Decision Tree | 87.5% | 0.78 | 0.79 | 0.76 |

## 📈 Training & Validation Pipeline

1. **Data Preprocessing**
   - StandardScaler normalization (feature scaling)
   - Handles missing values via forward fill
   - Categorical encoding for ordinal features

2. **Class Imbalance Handling**
   - SMOTE oversampling on training fold
   - Class weight adjustment: `{0: 1, 1: 1.5, 2: 3}`

3. **Model Selection**
   - Grid search + random search for hyperparameters
   - 5-fold stratified cross-validation
   - Selection by macro F1-score (prioritizes minority classes)

4. **Validation Strategy**
   - 80/20 train/test split with stratification
   - Cross-validation on training data
   - Holdout test set for final evaluation

## 🛠️ Feature Engineering

### Sensor Features (11 total)
- **Vibration Metrics**: Amplitude, RMS, Frequency
- **Thermal Metrics**: Surface Temp, Exhaust Temp
- **Acoustic Metrics**: dB Level, Frequency
- **Pressure Metrics**: Intake, Exhaust
- **Derived**: Frequency Band Energy, Amplitude Mean

### Analysis Results
- **Top 3 Most Important Features**: Vibration Amplitude, Surface Temperature, RMS Vibration
- **Correlation**: Moderate multicollinearity; kept for interpretability
- **Distribution**: Most features approximately normal; handled with scaling

## 📝 Usage Examples

### Batch Prediction (CSV Upload)
```bash
# Using Streamlit app
streamlit run app.py
# Upload CSV with columns: Vibration_Amplitude, RMS_Vibration, ...
```

### Single Prediction (API)
```python
import requests

payload = {
    "vibration_amplitude": 5.2,
    "rms_vibration": 2.1,
    "surface_temperature": 85.0,
    # ... (all 11 features)
}

response = requests.post(
    "http://localhost:8000/predict",
    json=payload
)
print(response.json())
# {"condition": "Healthy", "confidence": 0.92}
```

### Programmatic Inference
```python
from src.predictor import EnginePredictor
import pandas as pd

predictor = EnginePredictor()
data = pd.read_csv("sensor_data.csv")
predictions = predictor.predict(data)
print(predictions)
```

## 🐳 Docker Deployment

Build and run container:
```bash
docker build -t jet-engine-fault-detector .
docker run -p 8000:8000 -p 8501:8501 jet-engine-fault-detector
```

## 🧪 Testing

Unit tests cover:
- Model loading and inference
- Input validation and schema checking
- API endpoint functionality
- Edge cases (null values, out-of-range inputs)

```bash
pytest tests/ -v --cov=src
# Expected: 85%+ code coverage
```

## 📚 Model Artifacts

Trained models are persisted with metadata:
- **jet_fault_model_xgboost.pkl**: Best XGBoost pipeline
- **feature_metadata.pkl**: Feature names, expected ranges, classes

Regenerate artifacts:
```bash
jupyter nbconvert --to notebook --execute Untitled.ipynb
```

## 🔄 Data Files

| File | Purpose | Rows |
|------|---------|------|
| engine_fault_detection_dataset.csv | Full training dataset | 10,000 |
| sample_engine_fault_data.csv | Labeled test sample | 50 |
| sample_engine_fault_unlabeled.csv | Unlabeled inference sample | 300 |

Generate synthetic unlabeled data:
```bash
python generate_unlabeled_csv.py --rows 500
```

## 🎓 Key Learnings & Decisions

### Why XGBoost?
- Superior performance on imbalanced classification
- Built-in feature importance analysis
- Handles non-linear relationships well
- Production-proven in industry

### Class Imbalance Strategy
- SMOTE preferred over simple oversampling (reduces overfitting)
- Macro F1-score metric ensures minority class performance
- Class weights fine-tuned: 1:1.5:3 for Healthy:Faulty:Critical

### Why Not Deep Learning?
- Dataset size (10K) insufficient for neural networks
- XGBoost achieves 91%+ accuracy with simpler inference
- Better model interpretability for safety-critical domain

## 🔮 Future Enhancements

- [ ] Real-time streaming predictions via Kafka
- [ ] A/B testing framework for model updates
- [ ] Automated retraining pipeline (MLflow)
- [ ] Explainability (SHAP values per prediction)
- [ ] Anomaly detection for out-of-distribution inputs
- [ ] Multi-language API (gRPC support)

## 🤝 Contributing

Pull requests welcome! Please ensure:
- Code formatted with `black` and `isort`
- Tests pass: `pytest tests/`
- Linting passes: `flake8 src/`

## 📄 License

MIT License - see LICENSE file

## 📧 Contact

Questions? Reach out or open an issue.

---

**Last Updated**: Dec 2024 | **Model Version**: 1.0 | **Python**: 3.10+
