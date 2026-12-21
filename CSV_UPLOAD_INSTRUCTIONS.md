# 📤 CSV Files for Upload - Quick Start

## ✅ Your Test Data Files Are Ready!

5 CSV files have been created for you to upload and test the application.

---

## 📁 Available CSV Files

### 1. **test_data_healthy.csv** ✅ (START HERE)
- **10 rows** of healthy engine data
- **Expected:** All "Healthy" predictions
- **Perfect for:** First-time testing
- **Confidence:** 55-65%

### 2. **test_data_faulty.csv** ⚠️
- **10 rows** of faulty engine data
- **Expected:** Mostly "Faulty" predictions
- **Perfect for:** Testing fault detection
- **Confidence:** 50-70%

### 3. **test_data_critical.csv** 🚨
- **10 rows** of critical/severe engine data
- **Expected:** Mostly "Critical" predictions
- **Perfect for:** Testing emergency detection
- **Confidence:** 55-75%

### 4. **test_data_mixed.csv** 🔀
- **12 rows** with all three conditions (4+4+4)
- **Expected:** Mix of all classes
- **Perfect for:** Seeing visualizations
- **Confidence:** 20-70% (varies)

### 5. **test_data_large.csv** 📈
- **30 rows** with realistic distribution
- **Expected:** ~23% Healthy, ~33% Faulty, ~23% Critical
- **Perfect for:** Batch processing & performance testing
- **Confidence:** 20-70% (varies)

---

## 🚀 How to Use (3 Easy Steps)

### Step 1: Run the Dashboard
```bash
streamlit run app.py
```

### Step 2: Upload CSV
- Wait for browser to open (http://localhost:8501)
- Click **"Upload engine sensor data (CSV)"**
- Select one of these CSV files

### Step 3: See Results
- Data preview shows in a table
- Predictions appear immediately
- Charts show distribution and confidence
- Download results as CSV

---

## 📊 What You'll See

### For test_data_healthy.csv:
```
✅ All predictions: "Healthy"
📊 Bar chart: 10 healthy, 0 faulty, 0 critical
📈 Confidence: 55-65%
```

### For test_data_faulty.csv:
```
⚠️ Most predictions: "Faulty"
📊 Bar chart: 0-2 healthy, 8-10 faulty, 0-2 critical
📈 Confidence: 50-70%
```

### For test_data_critical.csv:
```
🚨 Most predictions: "Critical"
📊 Bar chart: 0-2 healthy, 0-2 faulty, 8-10 critical
📈 Confidence: 55-75%
```

### For test_data_mixed.csv:
```
🔀 Balanced mix: ~4 of each class
📊 Bar chart: Shows all three clearly
📈 Confidence: Spreads across range
✨ Charts look nice with all 3 classes!
```

### For test_data_large.csv:
```
📈 30 rows of realistic data
📊 Bar chart: Realistic distribution
📈 Processing: <1 second
⬇️ CSV export: Download all results
```

---

## 💡 Recommended Testing Order

| Step | File | Purpose | Time |
|------|------|---------|------|
| 1 | test_data_healthy.csv | Verify basic functionality | 2 min |
| 2 | test_data_mixed.csv | See visualizations work | 2 min |
| 3 | test_data_large.csv | Test batch processing | 2 min |
| **Total** | | | **6 min** |

---

## 🔄 Alternative: Use REST API

### Try the API Docs (Interactive)
1. Run: `python -m src.api`
2. Visit: http://localhost:8000/docs
3. Click `/predict-batch`
4. Click "Try it out"
5. Upload one of these CSV files
6. Click Execute

### Try with CURL
```bash
curl -X POST "http://localhost:8000/predict-batch" \
  -F "file=@test_data_healthy.csv"
```

---

## 📋 Column Information

All files have the same 11 columns:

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

**Order matters!** If columns are out of order, the app will show an error.

---

## ✨ Expected Results Summary

| File | Healthy | Faulty | Critical | Best For |
|------|---------|--------|----------|----------|
| healthy.csv | 100% | 0% | 0% | Single class test |
| faulty.csv | 0% | 100% | 0% | Single class test |
| critical.csv | 0% | 0% | 100% | Single class test |
| mixed.csv | 33% | 33% | 33% | Visualizations |
| large.csv | 23% | 33% | 23% | Batch processing |

---

## 🎯 Real-World Examples

### Example 1: Fleet Status Check
1. Upload `test_data_large.csv`
2. See which engines need attention
3. Download results for maintenance team
4. Done! 🎉

### Example 2: Quality Assurance
1. Upload `test_data_healthy.csv`
2. Verify predictions are correct
3. Upload `test_data_critical.csv`
4. Verify critical detection works
5. Approve system for production ✅

### Example 3: Performance Testing
1. Upload `test_data_large.csv`
2. Check processing time (should be <1s)
3. Download CSV results
4. Verify all features work
5. System is ready! 🚀

---

## 📞 Troubleshooting

### "Missing columns" error
❌ Problem: CSV headers don't match
✅ Solution: Use one of the provided files (they're correct)

### "Invalid CSV format" error
❌ Problem: File is .xlsx or .xls instead of .csv
✅ Solution: Save as CSV format in Excel

### "No data showing" error
❌ Problem: File is empty or corrupted
✅ Solution: Use the original files provided

### All predictions the same
❌ Unusual? This might be normal...
✅ Check: Try test_data_mixed.csv to see variation

### Processing is slow
❌ Problem: Large file or slow computer
✅ Solution: Try smaller file first (test_data_healthy.csv)

---

## 🔥 Quick Start Command

Copy and paste this in your terminal:

```bash
# Navigate to project
cd Jet-Engine-Fault-Pred-main

# Install dependencies (if needed)
pip install -r requirements.txt

# Run dashboard
streamlit run app.py

# In another terminal, verify setup works
python test_setup.py
```

Then:
1. Browser opens to http://localhost:8501
2. Click "Upload engine sensor data"
3. Select `test_data_healthy.csv`
4. See predictions! 🎉

---

## 📚 More Information

For detailed explanation of each file, see: **TEST_DATA_GUIDE.md**

For quick reference, see: **CSV_FILES_SUMMARY.txt**

---

## ✅ Verification Checklist

Before uploading, make sure:
- ✅ You can see all 5 CSV files in the project folder
- ✅ Streamlit dashboard is running
- ✅ Browser is open to http://localhost:8501
- ✅ You can see the "Upload engine sensor data" button
- ✅ You can browse to and select a CSV file

Then:
- ✅ File uploads
- ✅ Data preview appears
- ✅ Predictions show up
- ✅ Charts render
- ✅ You can download results

**All checked? You're ready! 🚀**

---

## 🎓 What You'll Learn

By testing these files, you'll understand:
- ✅ How the model works
- ✅ When it predicts healthy vs faulty vs critical
- ✅ How confident it is in predictions
- ✅ How to use the dashboard
- ✅ How the visualizations work
- ✅ How to export results

---

## 🎁 Bonus: Create Your Own CSV

Once you understand the format, you can:
1. Copy `test_data_healthy.csv`
2. Edit sensor values
3. Save as a new CSV
4. Upload to test

Realistic value ranges:
- Vibration_Amplitude: 1-10
- Surface_Temperature: 60-120°C
- Acoustic_dB: 70-115 dB
- etc.

See **TEST_DATA_GUIDE.md** for full ranges.

---

## 🚀 You're All Set!

Everything is ready. Just:
1. Run `streamlit run app.py`
2. Upload a CSV file
3. See predictions
4. That's it!

**Questions?** Check the documentation files:
- README.md - Full guide
- QUICKSTART.md - Setup guide
- TEST_DATA_GUIDE.md - Detailed CSV info
- MODEL_CARD.md - Model performance

---

**Happy Testing! 🎉**
