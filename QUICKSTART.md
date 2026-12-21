# Quick Start Guide

Get up and running with Jet Engine Fault Detection in minutes.

## 🚀 5-Minute Setup

### Prerequisites
- Python 3.10 or higher
- pip or conda

### Option 1: Local Development (Fastest)

```bash
# 1. Clone and navigate to project
cd Jet-Engine-Fault-Pred

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run Streamlit dashboard
streamlit run app.py
```

**Result**: Dashboard opens at `http://localhost:8501` ✅

### Option 2: Docker (Recommended for production)

```bash
# 1. Build and run with Docker Compose
docker-compose up

# 2. Access services
# - Dashboard: http://localhost:8501
# - API: http://localhost:8000
# - API Docs: http://localhost:8000/docs
```

**Result**: Both API and dashboard running ✅

---

## 📊 Using the Dashboard

### 1. Upload Data
- Go to **Predictions** tab
- Click "Upload engine sensor data (CSV)"
- Select your CSV file

### 2. View Results
- See data preview
- Get predictions and confidence scores
- View distribution charts

### 3. Explore Analytics
- Click **Analytics** tab for model performance
- See feature importance
- Compare models

### 4. Download Results
- Click "Download predictions as CSV"
- Results saved with timestamp

---

## 🔌 Using the REST API

### Single Prediction
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "vibration_amplitude": 5.2,
    "rms_vibration": 2.1,
    "vibration_frequency": 450.5,
    "surface_temperature": 85.0,
    "exhaust_temperature": 120.0,
    "acoustic_db": 95.0,
    "acoustic_frequency": 1200.0,
    "intake_pressure": 50.0,
    "exhaust_pressure": 75.0,
    "frequency_band_energy": 0.5,
    "amplitude_mean": 0.3
  }'
```

### Batch Prediction
```bash
curl -X POST "http://localhost:8000/predict-batch" \
  -F "file=@sensor_data.csv"
```

### View API Docs
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

---

## 🐍 Programmatic Usage

```python
from src.predictor import EnginePredictor
import pandas as pd

# Initialize predictor
predictor = EnginePredictor()

# Load data
df = pd.read_csv('sensor_data.csv')

# Make predictions
predictions = predictor.predict(df)

# View results
print(predictions)
#   prediction_class condition  confidence  prob_class_0  prob_class_1  prob_class_2
# 0                0    Healthy       0.92          0.92          0.07          0.01
# 1                1     Faulty       0.85          0.10          0.85          0.05
# ...
```

---

## 📁 Sample Data

### Quick Test with Included Data
```bash
# Dashboard: Upload sample_engine_fault_data.csv
# Or programmatically:
python -c "
from src.predictor import EnginePredictor
import pandas as pd

predictor = EnginePredictor()
df = pd.read_csv('sample_engine_fault_data.csv')
predictions = predictor.predict(df)
print(predictions)
"
```

### Generate Synthetic Data
```bash
python generate_unlabeled_csv.py --rows 500
# Creates: sample_engine_fault_unlabeled.csv
```

---

## 🧪 Run Tests

```bash
# Install test dependencies (included in requirements.txt)
pip install pytest pytest-cov

# Run all tests
pytest tests/ -v

# Run with coverage
pytest tests/ --cov=src --cov-report=html

# View coverage report
open htmlcov/index.html
```

---

## 🔧 Configuration

Create `.env` file from template:
```bash
cp .env.example .env
```

Edit `.env` for custom settings:
```
API_HOST=0.0.0.0
API_PORT=8000
LOG_LEVEL=INFO
```

---

## 📚 Common Tasks

### View Model Information
```python
from src.predictor import EnginePredictor

predictor = EnginePredictor()
info = predictor.get_model_info()
print(info)
```

### Check Feature Importance
```python
importance = predictor.get_feature_importance()
for feature, score in importance.items():
    print(f"{feature}: {score:.4f}")
```

### Single Prediction
```python
result = predictor.predict_single({
    'Vibration_Amplitude': 5.2,
    'RMS_Vibration': 2.1,
    # ... all 11 features
})
print(result)
```

---

## 🚨 Troubleshooting

### "Model not found" Error
- **Cause**: Artifacts missing
- **Fix**: Models should be in `artifacts/` directory
- **Check**: `ls artifacts/` should show `.pkl` files

### "Missing columns" Error
- **Cause**: CSV columns don't match required features
- **Fix**: Ensure CSV has all 11 columns: Vibration_Amplitude, RMS_Vibration, etc.
- **Check**: CSV headers should match exactly

### "Port already in use" Error
- **Cause**: Port 8000 or 8501 already in use
- **Fix**: Change port in `.env` or stop other services
- **Alternative**: `streamlit run app.py --server.port 8502`

### API won't start
- **Check**: `python -m src.api` directly
- **Logs**: Check console output for errors
- **Fix**: Ensure all dependencies installed: `pip install -r requirements.txt`

### Docker build fails
- **Check**: Docker installed: `docker --version`
- **Fix**: `docker system prune` to clean up
- **Rebuild**: `docker-compose down && docker-compose up --build`

---

## 📖 Next Steps

1. **Explore the Code**
   - Check `app.py` for Streamlit frontend
   - Review `src/api.py` for FastAPI backend
   - See `src/predictor.py` for model logic

2. **Read Documentation**
   - Full guide: `README.md`
   - Model details: `MODEL_CARD.md`
   - Contributing: `CONTRIBUTING.md`

3. **Integrate with Your System**
   - Use REST API for production
   - Run as containerized service
   - Monitor model performance

4. **Customize & Extend**
   - Add more models in training notebook
   - Enhance Streamlit dashboard
   - Implement new API features

---

## 💡 Tips

- **Dashboard**: Great for exploring data and visualizing predictions
- **API**: Best for production integration and high-throughput scenarios
- **Python SDK**: Useful for data science workflows and batch processing
- **Docker**: Recommended for production deployments and consistency

## ⚡ Performance Notes

- **Single prediction**: ~5-10ms on modern CPU
- **Batch processing**: 100 samples in <1 second
- **API throughput**: 1000+ predictions/second on single server
- **Memory usage**: ~200MB for model in memory

---

## 🆘 Need Help?

1. Check **Troubleshooting** section above
2. Review **README.md** for detailed documentation
3. See **MODEL_CARD.md** for model details
4. Open an issue on GitHub with:
   - Your OS and Python version
   - Steps to reproduce
   - Error messages/logs

---

**Happy predicting! 🚀**
