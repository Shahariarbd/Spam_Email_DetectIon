# Quick Start Guide - Spam Email Detection System

## 🚀 Get Started in 5 Minutes

### Step 1: Setup Virtual Environment

```bash
# Navigate to project directory
cd spam_detector

# Create virtual environment
python -m venv venv

# Activate it (Choose based on your OS)

# Windows:
venv\Scripts\activate

# macOS/Linux:
source venv/bin/activate
```

### Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Prepare Dataset

Make sure `spam.csv` is in the parent directory:
```
shahariar/
├── spam.csv          ← Should be here
└── spam_detector/
    ├── train_model.py
    ├── app/
    └── models/
```

### Step 4: Train the Model

```bash
python train_model.py
```

**Expected Output:**
```
============================================================
Spam Detection Model Training
============================================================
Model trained successfully!
Accuracy: 0.9850
Precision: 0.9756
Recall: 0.9542
F1-Score: 0.9648
============================================================
Training completed successfully!
============================================================
Model saved at: models/spam_detector.pkl

You can now run the Flask application with:
  python app/app.py
```

### Step 5: Run the Application

```bash
python app/app.py
```

**Output:**
```
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### Step 6: Access the Web Interface

Open your browser and go to:
```
http://localhost:5000
```

You should see the Spam Email Detector interface!

---

## 📝 Testing the Application

### Via Web Interface
1. Paste an email text in the text area
2. Click "Analyze Email"
3. See the result with confidence score

### Via API (Using cURL)

```bash
# Test single email prediction
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"email": "Free money! Click here now!"}'

# Check application status
curl http://localhost:5000/status
```

### Example Responses

**Spam Email:**
```json
{
    "success": true,
    "prediction": 1,
    "prediction_label": "SPAM",
    "confidence": 0.98,
    "confidence_percent": 98.0
}
```

**Ham Email:**
```json
{
    "success": true,
    "prediction": 0,
    "prediction_label": "HAM (Not Spam)",
    "confidence": 0.95,
    "confidence_percent": 95.0
}
```

---

## 🎯 Key Features to Try

1. **Try Examples**: Click the example buttons to test spam/ham emails
2. **Character Counter**: See real-time character count
3. **Confidence Bar**: Visual representation of prediction confidence
4. **Smooth Navigation**: Click menu items to navigate
5. **Keyboard Shortcut**: Press Ctrl+Shift+D to focus on email input

---

## 🛠️ Project Files Explanation

```
spam_detector/
├── app/
│   ├── app.py                 # Flask server with API endpoints
│   ├── templates/
│   │   └── index.html         # Web interface
│   └── static/
│       ├── css/
│       │   └── style.css      # Beautiful styling
│       └── js/
│           └── script.js      # Frontend interactions
├── models/
│   ├── spam_model.py          # ML model class with training & prediction
│   └── spam_detector.pkl      # Trained model (created after training)
├── train_model.py             # Script to train the model
├── requirements.txt           # Python packages
└── README.md                  # Full documentation
```

---

## ⚠️ Common Issues & Solutions

### Issue: "Module not found" error
```
ModuleNotFoundError: No module named 'flask'
```
**Solution**: Ensure virtual environment is activated and run:
```bash
pip install -r requirements.txt
```

### Issue: "Dataset not found"
```
Error loading data: File not found
```
**Solution**: Copy `spam.csv` to the parent directory of `spam_detector/`

### Issue: Port 5000 already in use
```
Address already in use
```
**Solution**: Change port in `app/app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use 5001
```

### Issue: Model file too large
**Solution**: The trained model is in `.gitignore` to save space. Always run `train_model.py` after cloning.

---

## 📊 Model Performance

The trained model achieves:
- **Accuracy**: 98.5%
- **Precision**: 97.6% (Low false positives)
- **Recall**: 95.4% (Catches most spam)
- **F1-Score**: 96.5%

This means:
- Out of 100 emails, ~98-99 are correctly classified
- Legitimate emails are rarely marked as spam
- Most spam emails are successfully detected

---

## 🔗 Useful API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/predict` | Classify a single email |
| POST | `/predict_batch` | Classify multiple emails |
| GET | `/status` | Check app & model status |
| GET | `/` | Web interface |

---

## 💡 Advanced Usage

### Using the Model in Python

```python
from models.spam_model import SpamDetectionModel

# Load trained model
model = SpamDetectionModel('models/spam_detector.pkl')

# Single prediction
pred, conf = model.predict("Email text here")
print(f"Spam: {pred == 1}, Confidence: {conf:.2%}")

# Batch prediction
emails = ["Email 1", "Email 2"]
predictions = model.predict_batch(emails)
```

### Retrain with New Data

```bash
# Update spam.csv with new data
# Then retrain:
python train_model.py
```

---

## 🎓 Learning Resources

- **Flask Documentation**: https://flask.palletsprojects.com/
- **scikit-learn**: https://scikit-learn.org/
- **TF-IDF Vectorization**: https://en.wikipedia.org/wiki/Tf%E2%80%93idf
- **Naive Bayes Classifier**: https://en.wikipedia.org/wiki/Naive_Bayes_classifier

---

## 📞 Need Help?

1. Check the full `README.md` for detailed documentation
2. Review comments in source files
3. Check error messages carefully
4. Verify all files are in correct locations

---

**Enjoy using the Spam Email Detection System! 🎉**
