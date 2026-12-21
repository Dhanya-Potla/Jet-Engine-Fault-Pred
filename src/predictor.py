"""Model loading and inference engine."""

import logging
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
import importlib

from .config import MODEL_DIR, METADATA_NAME, MODEL_NAME, REQUIRED_FEATURES, CLASS_LABELS

logger = logging.getLogger(__name__)


class EnginePredictor:
    """Wrapper for engine fault prediction model."""
    
    def __init__(self, model_path: Optional[Path] = None, metadata_path: Optional[Path] = None):
        """
        Initialize the predictor with model and metadata.
        
        Args:
            model_path: Path to the pickled model. Defaults to MODEL_DIR/MODEL_NAME
            metadata_path: Path to the pickled metadata. Defaults to MODEL_DIR/METADATA_NAME
        """
        self.model_path = model_path or MODEL_DIR / MODEL_NAME
        self.metadata_path = metadata_path or MODEL_DIR / METADATA_NAME
        
        # Compatibility shim for scikit-learn pickled artifacts
        self._apply_sklearn_compatibility_shim()
        
        # Load model and metadata
        self.model = self._load_model()
        self.metadata = self._load_metadata()
        
        logger.info(f"Predictor initialized with model: {self.model_path}")
    
    @staticmethod
    def _apply_sklearn_compatibility_shim():
        """Apply compatibility patch for scikit-learn version mismatches."""
        try:
            ct_module = importlib.import_module("sklearn.compose._column_transformer")
            if not hasattr(ct_module, "_RemainderColsList"):
                class _RemainderColsList(list):
                    pass
                setattr(ct_module, "_RemainderColsList", _RemainderColsList)
                logger.debug("Applied sklearn compatibility shim")
        except Exception as e:
            logger.warning(f"Could not apply sklearn shim: {e}")
    
    def _load_model(self):
        """Load the trained model from disk."""
        if not self.model_path.exists():
            raise FileNotFoundError(f"Model not found at {self.model_path}")
        
        try:
            model = joblib.load(self.model_path)
            logger.info(f"Model loaded from {self.model_path}")
            return model
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise
    
    def _load_metadata(self):
        """Load model metadata from disk."""
        if not self.metadata_path.exists():
            raise FileNotFoundError(f"Metadata not found at {self.metadata_path}")
        
        try:
            metadata = joblib.load(self.metadata_path)
            logger.info(f"Metadata loaded from {self.metadata_path}")
            return metadata
        except Exception as e:
            logger.error(f"Failed to load metadata: {e}")
            raise
    
    def validate_input(self, data: pd.DataFrame) -> Tuple[bool, Optional[str]]:
        """
        Validate input data has required columns and types.
        
        Args:
            data: Input DataFrame
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        # Check if required columns exist
        missing = [col for col in REQUIRED_FEATURES if col not in data.columns]
        if missing:
            return False, f"Missing columns: {', '.join(missing)}"
        
        # Check if data is numeric
        try:
            numeric_data = data[REQUIRED_FEATURES].astype(float)
        except (ValueError, TypeError):
            return False, "All values must be numeric"
        
        # Check for NaN values
        if numeric_data.isnull().any().any():
            return False, f"Found {numeric_data.isnull().sum().sum()} null values"
        
        return True, None
    
    def predict(self, data: pd.DataFrame) -> pd.DataFrame:
        """
        Make predictions on input data.
        
        Args:
            data: Input DataFrame with required features
            
        Returns:
            DataFrame with predictions and probabilities
        """
        # Validate input
        is_valid, error_msg = self.validate_input(data)
        if not is_valid:
            raise ValueError(error_msg)
        
        # Extract features in correct order
        X = data[REQUIRED_FEATURES].astype(float)
        
        # Make predictions
        predictions = self.model.predict(X)
        
        # Get prediction probabilities if available
        probabilities = None
        if hasattr(self.model, 'predict_proba'):
            probabilities = self.model.predict_proba(X)
        
        # Build results dataframe
        results = pd.DataFrame({
            'prediction_class': predictions,
            'condition': [CLASS_LABELS.get(p, f'Unknown_{p}') for p in predictions],
        })
        
        if probabilities is not None:
            results['confidence'] = np.max(probabilities, axis=1)
            
            # Add individual class probabilities
            classes = self.metadata.get('classes_', [0, 1, 2])
            for i, class_label in enumerate(classes):
                results[f'prob_class_{class_label}'] = probabilities[:, i]
        
        return results
    
    def predict_single(self, features: Dict[str, float]) -> Dict:
        """
        Make a prediction for a single sample.
        
        Args:
            features: Dictionary of feature values
            
        Returns:
            Dictionary with prediction and probabilities
        """
        # Convert to DataFrame
        df = pd.DataFrame([features])
        
        # Make prediction
        result = self.predict(df)
        
        # Return first row as dict
        return result.iloc[0].to_dict()
    
    def get_feature_importance(self) -> Optional[Dict[str, float]]:
        """
        Get feature importance scores from the model.
        
        Returns:
            Dictionary mapping feature names to importance scores, or None if not available
        """
        if hasattr(self.model, 'feature_importances_'):
            importances = self.model.feature_importances_
            features = REQUIRED_FEATURES
            
            if len(importances) == len(features):
                return dict(zip(features, importances))
        
        return None
    
    def get_model_info(self) -> Dict:
        """Get information about the model."""
        return {
            'model_type': type(self.model).__name__,
            'features': REQUIRED_FEATURES,
            'num_features': len(REQUIRED_FEATURES),
            'classes': self.metadata.get('classes_', [0, 1, 2]),
            'feature_importances': self.get_feature_importance()
        }
