# Test Data Files Guide

This document describes the CSV test files available for uploading and testing the application.

## 📁 Available Test Data Files

### 1. **test_data_healthy.csv** ✅
**Purpose:** Test predictions on healthy engines

- **Number of samples:** 10 rows
- **Expected prediction:** Healthy (Class 0)
- **Characteristics:**
  - Low vibration amplitude (2.0-2.5)
  - Low RMS vibration (1.1-1.3)
  - Normal surface temperature (68-73°C)
  - Normal exhaust temperature (99-103°C)
  - Lower acoustic levels (74-77 dB)
  - Lower pressure values

**When to use:** To verify the model correctly identifies normal, well-functioning engines

**Expected Results:**
- Confidence: 55-60%+ for Healthy class
- Other classes: Low probabilities

---

### 2. **test_data_faulty.csv** ⚠️
**Purpose:** Test predictions on faulty engines

- **Number of samples:** 10 rows
- **Expected prediction:** Faulty (Class 1)
- **Characteristics:**
  - Medium vibration amplitude (5.0-5.8)
  - Medium RMS vibration (2.0-2.4)
  - Elevated surface temperature (83-88°C)
  - Elevated exhaust temperature (118-124°C)
  - High acoustic levels (94-97 dB)
  - Medium-high pressure values

**When to use:** To verify the model detects faulty conditions that need maintenance

**Expected Results:**
- Confidence: 50-60% for Faulty class
- May see some probability spread across classes

---

### 3. **test_data_critical.csv** 🚨
**Purpose:** Test predictions on critically damaged engines

- **Number of samples:** 10 rows
- **Expected prediction:** Critical (Class 2)
- **Characteristics:**
  - High vibration amplitude (8.2-9.1)
  - High RMS vibration (3.3-3.8)
  - Very high surface temperature (108-114°C)
  - Very high exhaust temperature (158-164°C)
  - Very high acoustic levels (109-112 dB)
  - High pressure values

**When to use:** To verify the model identifies critical failures requiring immediate attention

**Expected Results:**
- Confidence: 55-70% for Critical class
- Strong signal in the model

---

### 4. **test_data_mixed.csv** 🔀
**Purpose:** Test mixed predictions with all three engine conditions

- **Number of samples:** 12 rows
- **Mix:** 4 Healthy + 4 Faulty + 4 Critical
- **Characteristics:** Varies across the full spectrum

**When to use:** To verify the model works across different conditions and see distribution

**Expected Results:**
- Roughly 33% each class
- Good test of model's ability to discriminate

**What you'll see:**
- Prediction Distribution chart showing 3 bars
- Confidence histogram spread across the range
- Summary statistics showing balance

---

### 5. **test_data_large.csv** 📊
**Purpose:** Test batch processing with 30 samples

- **Number of samples:** 30 rows
- **Mix:** 7 Healthy + 10 Faulty + 7 Critical + 6 varied
- **Characteristics:** Representative distribution

**When to use:** To test batch processing and performance with larger datasets

**Expected Results:**
- Fast processing (<1 second)
- Summary showing approximate distribution
- Confidence distribution spread

**Perfect for:**
- Testing batch prediction endpoint
- Verifying CSV export functionality
- Performance testing
- Generating reports

---

## 🎯 How to Use

### In Streamlit Dashboard

1. **Go to Predictions tab**
2. **Click "Upload engine sensor data (CSV)"**
3. **Select one of these files:**
   - For quick test: `test_data_healthy.csv`
   - For mixed results: `test_data_mixed.csv`
   - For batch testing: `test_data_large.csv`
4. **See results:**
   - Data preview
   - Prediction table
   - Distribution charts
   - Confidence histograms
5. **Download results:**
   - Click "Download predictions as CSV"

### Via REST API

#### Single Sample Prediction
```bash
curl -X POST "http://localhost:8000/predict" \
  -H "Content-Type: application/json" \
  -d '{
    "vibration_amplitude": 2.1,
    "rms_vibration": 1.2,
    "vibration_frequency": 350.5,
    "surface_temperature": 70.0,
    "exhaust_temperature": 100.5,
    "acoustic_db": 75.0,
    "acoustic_frequency": 600.0,
    "intake_pressure": 40.0,
    "exhaust_pressure": 65.0,
    "frequency_band_energy": 0.2,
    "amplitude_mean": 0.15
  }'
```

#### Batch Prediction (CSV Upload)
```bash
curl -X POST "http://localhost:8000/predict-batch" \
  -F "file=@test_data_healthy.csv"
```

---

## 📈 Expected Outputs

### For Healthy Data
```
✅ Healthy (100% of predictions)
Confidence: 55-65%
Other classes: 15-25% each
```

### For Faulty Data
```
⚠️ Faulty (80-90% of predictions)
Confidence: 50-70%
May see 10-20% misclassified as Healthy or Critical
```

### For Critical Data
```
🚨 Critical (70-85% of predictions)
Confidence: 55-75%
May see some classified as Faulty (10-30%)
```

### For Mixed Data
```
Distribution chart shows all 3 classes
Healthy: ~33%
Faulty: ~33%
Critical: ~33%
```

---

## 🔄 Comparison Across Files

| File | Size | Healthy | Faulty | Critical | Use Case |
|------|------|---------|--------|----------|----------|
| test_data_healthy.csv | 10 rows | 100% | 0% | 0% | Single class test |
| test_data_faulty.csv | 10 rows | 0% | 100% | 0% | Single class test |
| test_data_critical.csv | 10 rows | 0% | 0% | 100% | Single class test |
| test_data_mixed.csv | 12 rows | 33% | 33% | 33% | Multi-class test |
| test_data_large.csv | 30 rows | 23% | 33% | 23% | Batch processing |

---

## 💡 Tips for Testing

### Quick Verification (5 min)
1. Upload `test_data_healthy.csv`
2. Verify all predictions show "Healthy"
3. Download and check results

### Comprehensive Test (10 min)
1. Upload `test_data_mixed.csv`
2. Check prediction distribution (should show all 3 classes)
3. Review confidence scores
4. Download results

### Performance Test (5 min)
1. Upload `test_data_large.csv`
2. Check processing time (should be <1s)
3. Verify summary statistics
4. Test CSV export

### Model Validation (15 min)
1. Upload each file individually
2. Note prediction distribution
3. Compare with expected outputs (see above)
4. Check confidence thresholds

---

## 📊 Sensor Value Ranges

These ranges are realistic for jet engine sensors:

| Sensor | Healthy | Faulty | Critical |
|--------|---------|--------|----------|
| Vibration Amplitude | 2.0-2.5 | 5.0-5.8 | 8.2-9.1 |
| RMS Vibration | 1.1-1.3 | 2.0-2.4 | 3.3-3.8 |
| Vibration Frequency (Hz) | 340-365 | 440-470 | 640-670 |
| Surface Temp (°C) | 68-73 | 83-88 | 108-114 |
| Exhaust Temp (°C) | 99-103 | 118-124 | 158-164 |
| Acoustic dB | 74-77 | 94-97 | 109-112 |
| Acoustic Freq (Hz) | 590-615 | 1190-1220 | 1990-2020 |
| Intake Pressure (psi) | 39-43 | 48-53 | 78-84 |
| Exhaust Pressure (psi) | 64-68 | 73-78 | 118-124 |
| Frequency Band Energy | 0.19-0.23 | 0.48-0.54 | 0.78-0.84 |
| Amplitude Mean | 0.14-0.18 | 0.28-0.34 | 0.53-0.59 |

---

## 🎯 Testing Scenarios

### Scenario 1: "My engine seems fine"
- **Upload:** `test_data_healthy.csv`
- **Expected:** All "Healthy" predictions
- **Action:** Engine is good, no maintenance needed

### Scenario 2: "Engine is making noise"
- **Upload:** `test_data_faulty.csv`
- **Expected:** Mostly "Faulty" predictions
- **Action:** Schedule maintenance soon

### Scenario 3: "Emergency - engine failing!"
- **Upload:** `test_data_critical.csv`
- **Expected:** Mostly "Critical" predictions
- **Action:** Stop engine immediately

### Scenario 4: "Fleet status check"
- **Upload:** `test_data_large.csv`
- **Expected:** Mix of all conditions
- **Action:** Prioritize critical engines for maintenance

---

## 📝 Column Requirements

All CSV files must have exactly these 11 columns (order matters):

1. Vibration_Amplitude
2. RMS_Vibration
3. Vibration_Frequency
4. Surface_Temperature
5. Exhaust_Temperature
6. Acoustic_dB
7. Acoustic_Frequency
8. Intake_Pressure
9. Exhaust_Pressure
10. Frequency_Band_Energy
11. Amplitude_Mean

**No other columns should be present.**

---

## 🛠️ Creating Your Own Test Data

To create custom test data:

1. **Copy one of these files** (e.g., `test_data_healthy.csv`)
2. **Edit in Excel or any text editor**
3. **Keep the header row exactly as is**
4. **Modify sensor values** while keeping them realistic
5. **Save as CSV** (not .xlsx)
6. **Upload to the app**

### Quick Template
```csv
Vibration_Amplitude,RMS_Vibration,Vibration_Frequency,Surface_Temperature,Exhaust_Temperature,Acoustic_dB,Acoustic_Frequency,Intake_Pressure,Exhaust_Pressure,Frequency_Band_Energy,Amplitude_Mean
2.1,1.2,350.5,70.0,100.5,75.0,600.0,40.0,65.0,0.2,0.15
```

---

## ✅ Verification Checklist

Before uploading, verify your CSV:

- ✅ Has exactly 11 columns
- ✅ Column names match exactly (case-sensitive)
- ✅ No empty rows
- ✅ All values are numeric
- ✅ Sensor values are in realistic ranges
- ✅ Saved as .csv file
- ✅ File is readable (try opening in notepad)

---

## 🎓 Learning Path

1. **Start:** Upload `test_data_healthy.csv` → See healthy predictions
2. **Explore:** Upload `test_data_mixed.csv` → See all 3 classes
3. **Challenge:** Upload `test_data_large.csv` → See batch processing
4. **Create:** Make your own CSV → Test custom data

---

## 📞 Troubleshooting

### "Missing columns" error
- Ensure all 11 column names match exactly
- Check for extra spaces or typos in headers

### "Invalid CSV format" error
- Verify file is saved as .csv (not .xlsx)
- Check there are no special characters

### "Value out of range" error
- Use realistic sensor values from the ranges above
- Check data types (should be numbers, not text)

### All predictions are "Healthy"
- This is correct for `test_data_healthy.csv`
- Try `test_data_mixed.csv` to see variation

### Model seems wrong
- Try multiple test files
- Check the MODEL_CARD.md for expected accuracy
- Remember: 91.2% accuracy means ~1 in 11 predictions might be off

---

**Happy Testing! 🎉**

For questions, see QUICKSTART.md or README.md
