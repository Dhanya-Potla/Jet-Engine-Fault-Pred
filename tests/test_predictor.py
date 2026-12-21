"""Unit tests for the predictor module."""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.predictor import EnginePredictor
from src.config import REQUIRED_FEATURES


@pytest.fixture
def sample_data():
    """Create sample sensor data for testing."""
    return pd.DataFrame({
        'Vibration_Amplitude': [5.2, 3.1, 7.8],
        'RMS_Vibration': [2.1, 1.5, 3.2],
        'Vibration_Frequency': [450.5, 320.0, 650.0],
        'Surface_Temperature': [85.0, 72.0, 95.0],
        'Exhaust_Temperature': [120.0, 100.0, 140.0],
        'Acoustic_dB': [95.0, 80.0, 105.0],
        'Acoustic_Frequency': [1200.0, 800.0, 1500.0],
        'Intake_Pressure': [50.0, 45.0, 60.0],
        'Exhaust_Pressure': [75.0, 70.0, 85.0],
        'Frequency_Band_Energy': [0.5, 0.3, 0.7],
        'Amplitude_Mean': [0.3, 0.2, 0.4],
    })


@pytest.fixture
def predictor():
    """Initialize predictor for testing."""
    return EnginePredictor()


class TestPredictorInitialization:
    """Test predictor initialization."""
    
    def test_predictor_loads_model(self, predictor):
        """Test that model loads successfully."""
        assert predictor.model is not None
    
    def test_predictor_loads_metadata(self, predictor):
        """Test that metadata loads successfully."""
        assert predictor.metadata is not None
    
    def test_model_has_predict_method(self, predictor):
        """Test that model has predict method."""
        assert hasattr(predictor.model, 'predict')


class TestInputValidation:
    """Test input validation."""
    
    def test_valid_input_passes(self, predictor, sample_data):
        """Test that valid input passes validation."""
        is_valid, error = predictor.validate_input(sample_data)
        assert is_valid
        assert error is None
    
    def test_missing_columns_fails(self, predictor, sample_data):
        """Test that missing columns fail validation."""
        df = sample_data.drop('Vibration_Amplitude', axis=1)
        is_valid, error = predictor.validate_input(df)
        assert not is_valid
        assert 'Vibration_Amplitude' in error
    
    def test_null_values_fail(self, predictor, sample_data):
        """Test that null values fail validation."""
        df = sample_data.copy()
        df.loc[0, 'Surface_Temperature'] = None
        is_valid, error = predictor.validate_input(df)
        assert not is_valid
        assert 'null' in error.lower()
    
    def test_non_numeric_values_fail(self, predictor, sample_data):
        """Test that non-numeric values fail validation."""
        df = sample_data.copy()
        df.loc[0, 'Surface_Temperature'] = 'invalid'
        is_valid, error = predictor.validate_input(df)
        assert not is_valid


class TestPredictions:
    """Test prediction functionality."""
    
    def test_single_prediction_returns_dataframe(self, predictor, sample_data):
        """Test that predict returns a DataFrame."""
        result = predictor.predict(sample_data.iloc[:1])
        assert isinstance(result, pd.DataFrame)
    
    def test_single_prediction_has_required_columns(self, predictor, sample_data):
        """Test that prediction result has required columns."""
        result = predictor.predict(sample_data.iloc[:1])
        assert 'prediction_class' in result.columns
        assert 'condition' in result.columns
        assert 'confidence' in result.columns
    
    def test_prediction_class_in_valid_range(self, predictor, sample_data):
        """Test that prediction class is in valid range (0, 1, 2)."""
        result = predictor.predict(sample_data)
        assert all(result['prediction_class'].isin([0, 1, 2]))
    
    def test_confidence_in_valid_range(self, predictor, sample_data):
        """Test that confidence is between 0 and 1."""
        result = predictor.predict(sample_data)
        assert all((result['confidence'] >= 0) & (result['confidence'] <= 1))
    
    def test_condition_labels_valid(self, predictor, sample_data):
        """Test that condition labels are valid."""
        result = predictor.predict(sample_data)
        valid_conditions = ['Healthy', 'Faulty', 'Critical']
        assert all(result['condition'].isin(valid_conditions))
    
    def test_batch_prediction_matches_individual(self, predictor, sample_data):
        """Test that batch predictions match individual predictions."""
        batch_result = predictor.predict(sample_data)
        
        for idx, row in sample_data.iterrows():
            single_result = predictor.predict_single(row.to_dict())
            assert batch_result.iloc[idx]['prediction_class'] == single_result['prediction_class']
            np.testing.assert_almost_equal(
                batch_result.iloc[idx]['confidence'],
                single_result['confidence'],
                decimal=5
            )


class TestModelInfo:
    """Test model information."""
    
    def test_model_info_returns_dict(self, predictor):
        """Test that get_model_info returns a dictionary."""
        info = predictor.get_model_info()
        assert isinstance(info, dict)
    
    def test_model_info_has_required_keys(self, predictor):
        """Test that model info has required keys."""
        info = predictor.get_model_info()
        assert 'model_type' in info
        assert 'features' in info
        assert 'num_features' in info
    
    def test_model_has_correct_feature_count(self, predictor):
        """Test that model has correct number of features."""
        info = predictor.get_model_info()
        assert info['num_features'] == len(REQUIRED_FEATURES)
    
    def test_feature_importances_exist(self, predictor):
        """Test that feature importances can be retrieved."""
        importances = predictor.get_feature_importance()
        # Feature importances are optional, so we just check the type if they exist
        if importances is not None:
            assert isinstance(importances, dict)
            assert len(importances) > 0


class TestEdgeCases:
    """Test edge cases and error handling."""
    
    def test_empty_dataframe_fails(self, predictor):
        """Test that empty DataFrame raises error."""
        empty_df = pd.DataFrame(columns=REQUIRED_FEATURES)
        with pytest.raises((ValueError, IndexError)):
            predictor.predict(empty_df)
    
    def test_extreme_values_handled(self, predictor):
        """Test that extreme values are handled."""
        df = pd.DataFrame({col: [999.9] for col in REQUIRED_FEATURES})
        # Should not raise an error, just make a prediction
        result = predictor.predict(df)
        assert len(result) == 1
    
    def test_large_batch_handled(self, predictor, sample_data):
        """Test that large batches are handled."""
        large_df = pd.concat([sample_data] * 1000, ignore_index=True)
        result = predictor.predict(large_df)
        assert len(result) == len(large_df)


class TestFeatureImportance:
    """Test feature importance retrieval."""
    
    def test_feature_importance_sums_to_one(self, predictor):
        """Test that feature importances sum to approximately 1."""
        importances = predictor.get_feature_importance()
        if importances is not None:
            total = sum(importances.values())
            assert 0.9 < total <= 1.1  # Allow for floating point errors


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
