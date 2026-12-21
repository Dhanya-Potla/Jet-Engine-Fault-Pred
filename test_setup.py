#!/usr/bin/env python
"""Quick test to verify the project setup."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

try:
    print("=" * 60)
    print("TESTING PROJECT SETUP")
    print("=" * 60)
    
    # Test 1: Import predictor
    print("\n[1/5] Testing predictor import...")
    from src.predictor import EnginePredictor
    print("     ✅ Predictor module imported")
    
    # Test 2: Load predictor
    print("\n[2/5] Loading predictor...")
    predictor = EnginePredictor()
    print("     ✅ Predictor loaded successfully")
    
    # Test 3: Load sample data
    print("\n[3/5] Loading sample data...")
    import pandas as pd
    df = pd.read_csv('sample_engine_fault_data.csv')
    print(f"     ✅ Sample data loaded: {df.shape[0]} rows, {df.shape[1]} columns")
    
    # Test 4: Make predictions
    print("\n[4/5] Making predictions...")
    predictions = predictor.predict(df.iloc[:3])
    print(f"     ✅ Predictions successful")
    print("\n     Sample Results:")
    for idx, row in predictions.iterrows():
        print(f"       Row {idx}: {row['condition']} (confidence: {row['confidence']:.2%})")
    
    # Test 5: Get model info
    print("\n[5/5] Testing model info...")
    info = predictor.get_model_info()
    print(f"     ✅ Model Type: {info['model_type']}")
    print(f"     ✅ Features: {info['num_features']}")
    print(f"     ✅ Classes: {info['classes']}")
    
    print("\n" + "=" * 60)
    print("ALL TESTS PASSED ✅")
    print("=" * 60)
    print("\nProject is ready to use!")
    print("\nNext steps:")
    print("  1. Run Streamlit: streamlit run app.py")
    print("  2. Or run API: python -m src.api")
    print("  3. Or run tests: pytest tests/ -v")
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
