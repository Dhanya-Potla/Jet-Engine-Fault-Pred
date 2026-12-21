"""FastAPI application for model serving."""

import logging
from typing import List, Dict
from datetime import datetime
import uvicorn
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, validator
import pandas as pd
import io

from .config import (
    API_HOST, API_PORT, REQUIRED_FEATURES, CLASS_LABELS,
    MODEL_METADATA, LOG_LEVEL
)
from .predictor import EnginePredictor

# Configure logging
logging.basicConfig(level=getattr(logging, LOG_LEVEL))
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Jet Engine Fault Detection API",
    description="REST API for predicting jet engine faults from sensor data",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Initialize model
try:
    predictor = EnginePredictor()
    logger.info("Model loaded successfully")
except Exception as e:
    logger.error(f"Failed to load model: {e}")
    predictor = None


# ============================================================================
# Pydantic Models for Request/Response Validation
# ============================================================================

class SensorData(BaseModel):
    """Single sensor reading."""
    vibration_amplitude: float = Field(..., ge=0, le=15, description="Vibration amplitude (0-15)")
    rms_vibration: float = Field(..., ge=0, le=5, description="RMS vibration (0-5)")
    vibration_frequency: float = Field(..., ge=0, le=1000, description="Vibration frequency Hz (0-1000)")
    surface_temperature: float = Field(..., ge=20, le=150, description="Surface temperature °C (20-150)")
    exhaust_temperature: float = Field(..., ge=20, le=200, description="Exhaust temperature °C (20-200)")
    acoustic_db: float = Field(..., ge=60, le=120, description="Acoustic level dB (60-120)")
    acoustic_frequency: float = Field(..., ge=0, le=5000, description="Acoustic frequency Hz (0-5000)")
    intake_pressure: float = Field(..., ge=0, le=200, description="Intake pressure psi (0-200)")
    exhaust_pressure: float = Field(..., ge=0, le=200, description="Exhaust pressure psi (0-200)")
    frequency_band_energy: float = Field(..., ge=0, le=1, description="Frequency band energy (0-1)")
    amplitude_mean: float = Field(..., ge=0, le=1, description="Amplitude mean (0-1)")
    
    @validator('*')
    def check_finite(cls, v):
        """Ensure all values are finite numbers."""
        if v is None:
            raise ValueError('Value cannot be None')
        return float(v)
    
    class Config:
        schema_extra = {
            "example": {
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
            }
        }


class PredictionResponse(BaseModel):
    """Prediction response model."""
    condition: str = Field(..., description="Predicted engine condition")
    prediction_class: int = Field(..., description="Class code (0=Healthy, 1=Faulty, 2=Critical)")
    confidence: float = Field(..., ge=0, le=1, description="Confidence score (0-1)")
    probabilities: Dict[str, float] = Field(..., description="Per-class probabilities")
    timestamp: str = Field(..., description="Prediction timestamp")


class BatchPredictionResponse(BaseModel):
    """Batch prediction response."""
    total_samples: int
    predictions: List[PredictionResponse]
    summary: Dict[str, int]


class ModelInfoResponse(BaseModel):
    """Model information response."""
    name: str
    version: str
    accuracy: float
    macro_f1: float
    cv_score: float
    total_features: int
    classes: List[str]


# ============================================================================
# Health & Info Endpoints
# ============================================================================

@app.get("/health", tags=["System"])
def health_check() -> Dict:
    """Health check endpoint."""
    return {
        "status": "healthy" if predictor else "unhealthy",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/info", response_model=ModelInfoResponse, tags=["System"])
def model_info() -> ModelInfoResponse:
    """Get model information."""
    if not predictor:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return ModelInfoResponse(
        name="Jet Engine Fault Detector",
        version="1.0.0",
        accuracy=MODEL_METADATA["accuracy"],
        macro_f1=MODEL_METADATA["macro_f1"],
        cv_score=MODEL_METADATA["cv_score"],
        total_features=MODEL_METADATA["features"],
        classes=["Healthy", "Faulty", "Critical"]
    )


# ============================================================================
# Prediction Endpoints
# ============================================================================

@app.post("/predict", response_model=PredictionResponse, tags=["Predictions"])
def predict(sensor_data: SensorData) -> PredictionResponse:
    """
    Make a single prediction.
    
    Returns the predicted engine condition with confidence score and per-class probabilities.
    """
    if not predictor:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Convert request to dictionary with correct column names
        features = {
            'Vibration_Amplitude': sensor_data.vibration_amplitude,
            'RMS_Vibration': sensor_data.rms_vibration,
            'Vibration_Frequency': sensor_data.vibration_frequency,
            'Surface_Temperature': sensor_data.surface_temperature,
            'Exhaust_Temperature': sensor_data.exhaust_temperature,
            'Acoustic_dB': sensor_data.acoustic_db,
            'Acoustic_Frequency': sensor_data.acoustic_frequency,
            'Intake_Pressure': sensor_data.intake_pressure,
            'Exhaust_Pressure': sensor_data.exhaust_pressure,
            'Frequency_Band_Energy': sensor_data.frequency_band_energy,
            'Amplitude_Mean': sensor_data.amplitude_mean,
        }
        
        # Make prediction
        result = predictor.predict_single(features)
        
        # Format response
        return PredictionResponse(
            condition=result['condition'],
            prediction_class=int(result['prediction_class']),
            confidence=float(result['confidence']),
            probabilities={
                'healthy': float(result.get('prob_class_0', 0)),
                'faulty': float(result.get('prob_class_1', 0)),
                'critical': float(result.get('prob_class_2', 0)),
            },
            timestamp=datetime.now().isoformat()
        )
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Prediction error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.post("/predict-batch", response_model=BatchPredictionResponse, tags=["Predictions"])
def predict_batch(file: UploadFile = File(...)):
    """
    Make batch predictions from a CSV file.
    
    CSV must contain all required sensor columns.
    """
    if not predictor:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    try:
        # Read CSV from upload
        contents = file.file.read()
        df = pd.read_csv(io.StringIO(contents.decode('utf-8')))
        
        # Make predictions
        results = predictor.predict(df)
        
        # Format response
        predictions = []
        for _, row in results.iterrows():
            predictions.append(PredictionResponse(
                condition=row['condition'],
                prediction_class=int(row['prediction_class']),
                confidence=float(row['confidence']),
                probabilities={
                    'healthy': float(row.get('prob_class_0', 0)),
                    'faulty': float(row.get('prob_class_1', 0)),
                    'critical': float(row.get('prob_class_2', 0)),
                },
                timestamp=datetime.now().isoformat()
            ))
        
        # Summary statistics
        summary = {
            'healthy': sum(1 for p in predictions if p.condition == 'Healthy'),
            'faulty': sum(1 for p in predictions if p.condition == 'Faulty'),
            'critical': sum(1 for p in predictions if p.condition == 'Critical'),
        }
        
        return BatchPredictionResponse(
            total_samples=len(predictions),
            predictions=predictions,
            summary=summary
        )
    
    except pd.errors.ParserError:
        raise HTTPException(status_code=400, detail="Invalid CSV format")
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Batch prediction error: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


# ============================================================================
# Root endpoint
# ============================================================================

@app.get("/", tags=["System"])
def root() -> Dict:
    """Root endpoint with API information."""
    return {
        "name": "Jet Engine Fault Detection API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "docs": "/docs",
            "redoc": "/redoc",
            "health": "/health",
            "info": "/info",
            "predict": "/predict (POST)",
            "predict_batch": "/predict-batch (POST)"
        }
    }


# ============================================================================
# Main
# ============================================================================

if __name__ == "__main__":
    logger.info(f"Starting Jet Engine Fault Detection API")
    logger.info(f"Server: {API_HOST}:{API_PORT}")
    
    uvicorn.run(
        app,
        host=API_HOST,
        port=API_PORT,
        log_level=LOG_LEVEL.lower()
    )
