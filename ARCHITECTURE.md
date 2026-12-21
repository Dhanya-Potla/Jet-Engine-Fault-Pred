# System Architecture

Complete architecture overview of the Jet Engine Fault Detection system.

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACES                           │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────────────┐    ┌──────────────────────┐      │
│  │  Streamlit Dashboard │    │   REST API Docs      │      │
│  │   (Port 8501)        │    │  (Swagger UI)        │      │
│  │                      │    │  (Port 8000)         │      │
│  │  • Predictions Tab   │    │                      │      │
│  │  • Analytics Tab     │    │  • /predict          │      │
│  │  • Model Info Tab    │    │  • /predict-batch    │      │
│  │  • CSV Upload        │    │  • /health           │      │
│  │  • Visualizations    │    │  • /info             │      │
│  │  • Download Results  │    │                      │      │
│  └──────────────────────┘    └──────────────────────┘      │
│           │                              │                   │
└─────────────────────────────────────────────────────────────┘
            │                              │
            │                              │
            └──────────────┬───────────────┘
                           │
┌─────────────────────────────────────────────────────────────┐
│                  API LAYER (src/api.py)                     │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌────────────────────────────────────────────────────┐    │
│  │            FastAPI Application                      │    │
│  │                                                     │    │
│  │  • Request Validation (Pydantic)                   │    │
│  │  • Route Handlers                                  │    │
│  │  • Error Handling                                  │    │
│  │  • Response Formatting                             │    │
│  │  • API Documentation                               │    │
│  └────────────────────────────────────────────────────┘    │
│                           │                                   │
└───────────────────────────┼───────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│          PREDICTOR LAYER (src/predictor.py)                │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌────────────────────────────────────────────────────┐    │
│  │      EnginePredictor Class                         │    │
│  │                                                     │    │
│  │  • Model Loading                                   │    │
│  │  • Input Validation                                │    │
│  │  • sklearn Compatibility                           │    │
│  │  • Batch Prediction                                │    │
│  │  • Feature Importance                              │    │
│  │  • Error Handling                                  │    │
│  └────────────────────────────────────────────────────┘    │
│                           │                                   │
└───────────────────────────┼───────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│            MODEL LAYER (artifacts/)                         │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────────────┐    ┌──────────────────────┐      │
│  │  Trained XGBoost     │    │   Feature Metadata   │      │
│  │  Classifier Pipeline │    │   (feature_metadata  │      │
│  │                      │    │    .pkl)             │      │
│  │  • Feature Scaling   │    │                      │      │
│  │  • XGBoost Model     │    │  • Feature Names     │      │
│  │  • 91.2% Accuracy    │    │  • Class Labels      │      │
│  │                      │    │  • Feature Ranges    │      │
│  └──────────────────────┘    └──────────────────────┘      │
│                                                               │
└─────────────────────────────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────┐
│                  DATA SOURCES                               │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  • CSV Upload (batch predictions)                           │
│  • JSON Request (single predictions)                        │
│  • Sample Data Files                                        │
│  • Training Dataset                                         │
│                                                               │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Data Flow Diagram

### Single Prediction Flow

```
User Input (JSON)
      │
      ▼
┌─────────────────────┐
│ Pydantic Validation │  (Request validation)
└─────────────────────┘
      │
      ▼
┌─────────────────────┐
│ EnginePredictor     │
│ .predict_single()   │  (Load model, preprocess)
└─────────────────────┘
      │
      ▼
┌─────────────────────┐
│ XGBoost Model       │  (Inference)
└─────────────────────┘
      │
      ▼
┌─────────────────────┐
│ Format Response     │  (Add probabilities, confidence)
└─────────────────────┘
      │
      ▼
JSON Response (class, confidence, probabilities)
```

### Batch Prediction Flow

```
CSV File Upload
      │
      ▼
┌──────────────────────┐
│ Parse CSV            │  (Read and validate)
└──────────────────────┘
      │
      ▼
┌──────────────────────┐
│ Validate DataFrame   │  (Check columns, types, ranges)
└──────────────────────┘
      │
      ▼
┌──────────────────────┐
│ EnginePredictor      │
│ .predict()           │  (Batch inference)
└──────────────────────┘
      │
      ▼
┌──────────────────────┐
│ XGBoost Model        │  (Parallel processing)
│ (Vectorized)         │
└──────────────────────┘
      │
      ▼
┌──────────────────────┐
│ Format Results       │  (Add probabilities, summary)
└──────────────────────┘
      │
      ▼
JSON Response (predictions list + summary statistics)
```

---

## 🔧 Component Interaction Diagram

```
app.py (Streamlit Dashboard)
    │
    ├──→ Read Features
    │    └──→ src/config.py
    │
    ├──→ Make Predictions
    │    └──→ src/predictor.py
    │        └──→ artifacts/jet_fault_model_xgboost.pkl
    │            └──→ src/config.py (feature metadata)
    │
    └──→ Display Results
         └──→ matplotlib / seaborn


src/api.py (FastAPI Server)
    │
    ├──→ Parse Requests
    │    └──→ pydantic models
    │
    ├──→ Validate Input
    │    └──→ src/config.py (feature definitions)
    │
    ├──→ Make Predictions
    │    └──→ src/predictor.py
    │
    └──→ Return Response
         └──→ pydantic models


src/predictor.py (Model Inference)
    │
    ├──→ Load Model
    │    └──→ artifacts/jet_fault_model_xgboost.pkl
    │
    ├──→ Validate Input
    │    └──→ src/config.py
    │
    ├──→ Preprocess Data
    │    └──→ StandardScaler (from model pipeline)
    │
    ├──→ Predict
    │    └──→ XGBoost Pipeline
    │
    └──→ Post-process Results
         └──→ src/config.py (class labels)


src/config.py (Configuration)
    │
    ├──→ Feature Definitions (11 sensors)
    ├──→ Class Labels (0, 1, 2)
    ├──→ Paths & Directories
    ├──→ Model Settings
    └──→ API Settings
```

---

## 🌐 Network/Deployment Architecture

### Docker Compose Setup

```
┌─────────────────────────────────────────────────────┐
│          Docker Network                             │
├─────────────────────────────────────────────────────┤
│                                                      │
│  ┌────────────────────┐     ┌────────────────────┐ │
│  │  API Container     │     │ Dashboard Container│ │
│  │                    │     │                    │ │
│  │  • Port 8000       │     │ • Port 8501        │ │
│  │  • FastAPI         │     │ • Streamlit        │ │
│  │  • Health checks   │     │ • Web UI           │ │
│  │  • Logs volume     │     │ • Logs volume      │ │
│  │                    │     │                    │ │
│  └────────────────────┘     └────────────────────┘ │
│          │                           │             │
│          └───────────┬───────────────┘             │
│                      │                             │
│          ┌───────────▼──────────┐                 │
│          │  Shared Volumes      │                 │
│          │  • artifacts/        │                 │
│          │  • logs/             │                 │
│          └──────────────────────┘                 │
│                                                      │
└─────────────────────────────────────────────────────┘
            │                        │
            ▼                        ▼
        Host Port 8000          Host Port 8501
```

### Local Deployment

```
┌─────────────────────────────────────────┐
│          Local Machine                  │
├─────────────────────────────────────────┤
│                                         │
│  ┌─────────────────────────────────┐  │
│  │ Python Virtual Environment      │  │
│  │                                 │  │
│  │  ┌──────────────┐               │  │
│  │  │ Streamlit    │               │  │
│  │  │ Port 8501    │               │  │
│  │  └──────────────┘               │  │
│  │                                 │  │
│  │  OR                             │  │
│  │                                 │  │
│  │  ┌──────────────┐               │  │
│  │  │ FastAPI      │               │  │
│  │  │ Port 8000    │               │  │
│  │  └──────────────┘               │  │
│  │                                 │  │
│  │  Dependencies:                  │  │
│  │  • scikit-learn                 │  │
│  │  • xgboost                      │  │
│  │  • pandas                       │  │
│  │  • streamlit (optional)         │  │
│  │  • fastapi (optional)           │  │
│  │                                 │  │
│  └─────────────────────────────────┘  │
│                                         │
│  Artifacts:                            │
│  • models (.pkl files)                 │
│  • data (.csv files)                   │
│                                         │
└─────────────────────────────────────────┘
```

---

## 📦 Module Dependencies Graph

```
app.py
├── streamlit
├── pandas
├── numpy
├── matplotlib
├── seaborn
└── src.predictor

src/api.py
├── fastapi
├── uvicorn
├── pydantic
├── pandas
└── src.predictor

src/predictor.py
├── joblib (model loading)
├── pandas (data handling)
├── numpy (numerical ops)
├── scikit-learn (preprocessing)
└── importlib (compatibility)

src/config.py
├── pathlib
└── os

External: Tests (pytest)
├── pytest
├── pandas
├── numpy
└── src.predictor
```

---

## 🔄 Request Flow Examples

### Example 1: Streamlit Dashboard Upload

```
1. User uploads CSV file
2. Streamlit reads file → pandas DataFrame
3. app.py imports EnginePredictor
4. EnginePredictor loads model from artifacts/
5. app.py validates data with predictor.validate_input()
6. app.py calls predictor.predict(df)
7. Predictor scales features using pipeline
8. Pipeline passes to XGBoost model
9. Model returns predictions & probabilities
10. app.py formats results
11. app.py displays charts & tables
12. User can download results as CSV
```

### Example 2: REST API Single Prediction

```
1. Client sends POST request to /predict
   with JSON body (11 sensor values)
2. FastAPI receives request
3. Pydantic validates against SensorData model
4. API handler converts JSON to dict
5. EnginePredictor.predict_single() called
6. Predictor validates input
7. Predictor converts to DataFrame
8. Model pipeline preprocesses
9. XGBoost makes prediction
10. Probabilities extracted
11. PredictionResponse formatted
12. JSON response returned to client
```

### Example 3: REST API Batch Predictions

```
1. Client uploads CSV file to /predict-batch
2. FastAPI receives file
3. API reads CSV → pandas DataFrame
4. EnginePredictor.predict() called
5. Predictor validates all rows
6. DataFrame passed to model pipeline
7. Pipeline processes all rows (vectorized)
8. XGBoost makes batch predictions
9. Results formatted with probabilities
10. Summary statistics calculated
11. BatchPredictionResponse created
12. JSON response returned with all predictions
```

---

## 🔐 Security Architecture

```
Input Validation Layer
├── Pydantic type checking
├── Range validation for sensor values
├── Missing value detection
└── Type coercion

Data Processing Layer
├── Immutable copies of data
├── No external command execution
└── Memory-safe operations

Model Inference
├── Read-only model loading
├── No model modification
└── Safe prediction execution

API Security
├── CORS handling (configurable)
├── Request size limits
├── Input sanitization
└── Error message sanitization
```

---

## 🎯 Scalability Considerations

### Horizontal Scaling (Multiple Instances)

```
                    ┌──────────────────┐
                    │  Load Balancer   │
                    │  (nginx/HAProxy) │
                    └────────┬─────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
   ┌─────────┐          ┌─────────┐         ┌─────────┐
   │ API #1  │          │ API #2  │         │ API #N  │
   │Port 8000│          │Port 8000│         │Port 8000│
   └────┬────┘          └────┬────┘         └────┬────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                    ┌────────▼────────┐
                    │  Shared Artifacts│
                    │  & Models        │
                    │  (NFS/S3)        │
                    └──────────────────┘
```

### Vertical Scaling (Larger Instances)

```
Single Server (Higher Specs)
├── More CPU cores → Faster predictions
├── More RAM → Larger batch processing
├── GPU support (optional) → Faster ML inference
└── SSD storage → Faster model loading
```

---

## 📊 Performance Characteristics

```
Operation          | Time        | Throughput | Resource Use
─────────────────────────────────────────────────────────────
Model Load         | ~1s         | 1/server   | 200MB RAM
Single Prediction  | 5-10ms      | 100-200/s  | Minimal
Batch (100 samples)| <1s         | 100+/s     | 50MB RAM (temp)
API Request        | 20-30ms     | 30-50/s    | Per request
Streamlit Response | 500-1000ms  | 1/s        | Per session
```

---

## 🔄 Data Flow Lifecycle

```
Training Phase (Notebook)
├── Load data
├── EDA & exploration
├── Preprocessing
├── Model training
├── Evaluation
└── Persist to artifacts/

Serving Phase (Application)
├── Load model from artifacts/
├── Receive input (CSV or JSON)
├── Validate input
├── Preprocess (scaling)
├── Inference
├── Format output
└── Return predictions

Monitoring Phase (Production)
├── Track prediction distribution
├── Monitor latency
├── Log errors
├── Collect user feedback
└── Plan retraining
```

---

## 🎓 Learning Resources in Architecture

### For ML Engineers
- Predictor layer architecture (src/predictor.py)
- Model pipeline design
- Input validation strategies
- Feature preprocessing

### For Backend Engineers
- API layer architecture (src/api.py)
- Request/response design
- Error handling patterns
- Configuration management

### For DevOps Engineers
- Container architecture (Dockerfile)
- Multi-service orchestration (docker-compose)
- Volume management
- Health checks

### For System Designers
- Scalability patterns
- High-level architecture
- Component interactions
- Data flow design

---

## 🚀 Future Architecture Enhancements

```
Current Setup
     │
     ├──→ Add Message Queue (Kafka)
     │    └──→ Async predictions
     │
     ├──→ Add Caching Layer (Redis)
     │    └──→ Fast repeated predictions
     │
     ├──→ Add Monitoring (Prometheus)
     │    └──→ Metrics collection
     │
     ├──→ Add Model Registry (MLflow)
     │    └──→ Version management
     │
     └──→ Add Kubernetes Orchestration
          └──→ Auto-scaling
```

---

**Last Updated:** December 2024
**Architecture Version:** 1.0
**Status:** Production-Ready
