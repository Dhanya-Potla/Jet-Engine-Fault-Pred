# Project Structure

Complete directory and file organization of the Jet Engine Fault Detection project.

## Directory Tree

```
Jet-Engine-Fault-Pred/
│
├── 📄 README.md                          # Main documentation (START HERE)
├── 📄 QUICKSTART.md                      # 5-minute getting started guide
├── 📄 MODEL_CARD.md                      # Detailed model documentation
├── 📄 CONTRIBUTING.md                    # Contributing guidelines
├── 📄 PROJECT_STRUCTURE.md               # This file
├── 📄 LICENSE                            # MIT License
│
├── 📋 Configuration Files
│   ├── requirements.txt                  # Python dependencies
│   ├── .env.example                      # Environment variables template
│   ├── .gitignore                        # Git ignore patterns
│   ├── .dockerignore                     # Docker ignore patterns
│   ├── Dockerfile                        # Container configuration
│   └── docker-compose.yml                # Multi-container orchestration
│
├── 🎯 Application Files
│   ├── app.py                            # Streamlit dashboard (main entry point)
│   │   └── Features: Predictions, Analytics, Model Info tabs
│   │
│   └── 📂 src/                           # Core application package
│       ├── __init__.py                   # Package initializer
│       ├── api.py                        # FastAPI REST API (production)
│       │   ├── /health                   # Health check endpoint
│       │   ├── /info                     # Model information endpoint
│       │   ├── /predict                  # Single prediction
│       │   └── /predict-batch            # Batch predictions
│       │
│       ├── predictor.py                  # Model inference engine
│       │   ├── EnginePredictor class
│       │   ├── Model loading
│       │   ├── Input validation
│       │   ├── Predictions
│       │   └── Feature importance
│       │
│       └── config.py                     # Configuration management
│           ├── Paths & directories
│           ├── Feature definitions
│           ├── Class labels
│           └── Model metadata
│
├── 📊 Data Files
│   ├── engine_fault_detection_dataset.csv    # Main training dataset (10K samples)
│   ├── sample_engine_fault_data.csv          # Labeled test sample (50 samples)
│   ├── sample_engine_fault_unlabeled.csv     # Unlabeled samples (300 rows)
│   └── generate_unlabeled_csv.py             # Script to generate synthetic data
│
├── 🤖 Models & Artifacts
│   └── 📂 artifacts/
│       ├── jet_fault_model_xgboost.pkl       # Trained XGBoost model (BEST)
│       ├── jet_fault_model_decision_tree.pkl # Trained Decision Tree model
│       └── feature_metadata.pkl              # Feature schema & metadata
│
├── 🧪 Testing
│   └── 📂 tests/
│       ├── __init__.py                   # Test package initializer
│       ├── test_predictor.py             # Unit tests for predictor
│       │   ├── Initialization tests
│       │   ├── Input validation tests
│       │   ├── Prediction tests
│       │   ├── Model info tests
│       │   └── Edge case tests
│       └── conftest.py (optional)        # Pytest fixtures & configuration
│
├── 📓 Jupyter Notebooks
│   └── Untitled.ipynb                    # Complete ML pipeline
│       ├── Data exploration (EDA)
│       ├── Data preprocessing
│       ├── Model training
│       ├── Cross-validation
│       ├── Model comparison
│       ├── Hyperparameter tuning
│       └── Model persistence
│
└── 📂 logs/ (created at runtime)
    └── application.log                   # Application logs
```

## File Descriptions

### Root Documentation

| File | Purpose |
|------|---------|
| `README.md` | Complete project documentation with badges, features, and usage |
| `QUICKSTART.md` | Fast 5-minute setup guide with examples |
| `MODEL_CARD.md` | Machine learning model details, performance, limitations |
| `CONTRIBUTING.md` | Guidelines for contributing to the project |
| `LICENSE` | MIT License text |

### Configuration

| File | Purpose |
|------|---------|
| `requirements.txt` | Python package dependencies with versions |
| `.env.example` | Template for environment variables |
| `.gitignore` | Git ignore patterns (Python, IDE, OS, etc.) |
| `.dockerignore` | Docker ignore patterns for smaller images |
| `Dockerfile` | Multi-stage container configuration |
| `docker-compose.yml` | Compose file for API + Dashboard services |

### Application Code

| File | Purpose |
|------|---------|
| `app.py` | Streamlit interactive dashboard (3 tabs: Predict, Analytics, About) |
| `src/api.py` | FastAPI REST server with 5 endpoints |
| `src/predictor.py` | Model inference class (validation, prediction, info) |
| `src/config.py` | Configuration constants and paths |

### Data

| File | Purpose |
|------|---------|
| `engine_fault_detection_dataset.csv` | 10,000 labeled training samples |
| `sample_engine_fault_data.csv` | 50 labeled samples for quick testing |
| `sample_engine_fault_unlabeled.csv` | 300 unlabeled samples for prediction |
| `generate_unlabeled_csv.py` | Script to create synthetic test data |

### Models & Artifacts

| File | Purpose |
|------|---------|
| `jet_fault_model_xgboost.pkl` | Trained XGBoost model (selected for best performance) |
| `jet_fault_model_decision_tree.pkl` | Baseline Decision Tree model |
| `feature_metadata.pkl` | Feature names, ranges, classes |

### Testing

| File | Purpose |
|------|---------|
| `test_predictor.py` | 25+ unit tests covering all predictor functionality |
| `test_*.py` | Additional integration/API tests |

### Notebooks

| File | Purpose |
|------|---------|
| `Untitled.ipynb` | Complete ML pipeline: EDA → Training → Evaluation → Export |

## Module Dependencies

```
app.py (Streamlit Dashboard)
├── streamlit
├── pandas
├── numpy
├── matplotlib
├── seaborn
├── joblib
└── src.predictor

src/api.py (FastAPI REST API)
├── fastapi
├── uvicorn
├── pydantic
├── pandas
├── joblib
└── src.predictor

src/predictor.py (Model Inference)
├── joblib
├── pandas
├── numpy
├── scikit-learn (sklearn)
└── importlib

src/config.py (Configuration)
├── pathlib
└── os
```

## Development Workflow

```
1. Development
   ├── Edit code in src/
   ├── Run tests: pytest tests/
   └── Format code: black src/ tests/

2. Testing
   ├── Unit tests: pytest tests/test_predictor.py
   ├── Integration tests: src/api.py
   └── Manual testing: app.py & API endpoints

3. Deployment
   ├── Option A: Docker Compose
   │  └── docker-compose up
   │
   ├── Option B: Streamlit
   │  └── streamlit run app.py
   │
   └── Option C: FastAPI
      └── python -m src.api

4. Monitoring
   ├── Check API health: /health
   ├── View API docs: /docs
   └── Monitor predictions
```

## Key Characteristics

### Modularity
- Clear separation: Dashboard (app.py) vs API (src/api.py) vs Model (src/predictor.py)
- Configuration centralized in `src/config.py`
- Reusable EnginePredictor class

### Scalability
- API can run on multiple workers (uvicorn)
- Dashboard suitable for concurrent users (Streamlit)
- Easily containerized with Docker

### Production-Ready
- Comprehensive error handling
- Input validation
- Logging and monitoring
- API documentation (Swagger UI)
- Health checks
- Configuration management

### Developer-Friendly
- Clear project structure
- Comprehensive documentation
- Example code throughout
- Unit tests with high coverage
- Code formatting standards (black, isort, flake8)

### Data Science
- Notebook for reproducible research
- Sample data included
- Configuration for easy experimentation
- Feature and class definitions centralized

## Getting Started by Use Case

### I want to try predictions quickly
1. See `QUICKSTART.md` → Option 1 or 2
2. Run Streamlit: `streamlit run app.py`
3. Upload CSV from `sample_engine_fault_data.csv`

### I want to build an application using this model
1. Read `API` section in `README.md`
2. Use REST API: `python -m src.api`
3. View docs: http://localhost:8000/docs

### I want to integrate this model in Python code
1. Read `Programmatic Inference` section in `README.md`
2. Use `src/predictor.py` directly
3. See `test_predictor.py` for examples

### I want to understand the model deeply
1. Read `MODEL_CARD.md` for technical details
2. Run `Untitled.ipynb` to see training process
3. Check feature importance and performance metrics

### I want to contribute improvements
1. Read `CONTRIBUTING.md`
2. Set up development environment
3. Run tests: `pytest tests/ -v`
4. Submit pull request

---

**Last Updated**: December 2024
