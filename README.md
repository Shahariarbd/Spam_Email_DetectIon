# Spam Email Detection System

A machine learning-powered web application for detecting spam emails with high accuracy. Built with Flask, scikit-learn, and modern web technologies.

## 📋 Features

- **Machine Learning Model**: Uses Naive Bayes classifier with TF-IDF vectorization
- **Web Interface**: Beautiful, responsive UI for real-time spam detection
- **REST API**: Full-featured API for integration with other systems
- **Batch Processing**: Classify multiple emails at once
- **High Accuracy**: Trained on real-world spam and ham datasets
- **Privacy Focused**: Email content is processed locally, not stored

## 🛠️ Technology Stack

- **Backend**: Python Flask
- **ML Framework**: scikit-learn
- **Data Processing**: pandas, numpy
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: Not required (model-based prediction)

## 📁 Project Structure

```
spam_detector/
├── app/
│   ├── __init__.py
│   ├── app.py                 # Flask application
│   ├── templates/
│   │   └── index.html         # Main web interface
│   └── static/
│       ├── css/
│       │   └── style.css      # Styling
│       └── js/
│           └── script.js      # Frontend logic
├── models/
│   ├── __init__.py
│   ├── spam_model.py          # ML model class
│   └── spam_detector.pkl      # Trained model (generated)
├── requirements.txt           # Python dependencies
├── train_model.py            # Training script
├── README.md                 # This file
└── .gitignore               # Git ignore rules
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or navigate to the project directory**:
```bash
cd path/to/spam_detector
```

2. **Create a virtual environment** (recommended):
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Ensure the dataset is in place**:
   - Copy `spam.csv` to the parent directory of `spam_detector/`
   - The file should be at: `../spam.csv` relative to this folder

### Training the Model

Before running the application, you need to train the model:

```bash
python train_model.py
```

This will:
- Load the spam dataset
- Train a Naive Bayes classifier
- Save the trained model to `models/spam_detector.pkl`
- Display model performance metrics

Expected output:
```
============================================================
Spam Detection Model Training
============================================================
Model trained successfully!
Accuracy: 0.9850
Precision: 0.9756
Recall: 0.9542
F1-Score: 0.9648
```

### Running the Application

Start the Flask development server:

```bash
python app/app.py
```

The application will be available at:
- **URL**: http://localhost:5000
- **Local Network**: http://<your-ip>:5000

### Using the Web Interface

1. Navigate to http://localhost:5000
2. Enter or paste an email message in the text area
3. Click "Analyze Email" to get predictions
4. Results will show:
   - Classification (SPAM or HAM)
   - Confidence level with visual bar
   - Recommendation

## 🔌 API Endpoints

### Single Prediction

**Endpoint**: `POST /predict`

**Request**:
```json
{
    "email": "Your email text here..."
}
```

**Response** (Success):
```json
{
    "success": true,
    "message": "Prediction successful",
    "prediction": 0,
    "prediction_label": "HAM (Not Spam)",
    "confidence": 0.95,
    "confidence_percent": 95.0
}
```

**Response** (Error):
```json
{
    "success": false,
    "message": "No email text provided",
    "error": "Missing \"email\" field in request"
}
```

### Batch Predictions

**Endpoint**: `POST /predict_batch`

**Request**:
```json
{
    "emails": [
        "First email text...",
        "Second email text...",
        "Third email text..."
    ]
}
```

**Response**:
```json
{
    "success": true,
    "message": "Successfully predicted 3 emails",
    "predictions": [
        {
            "email": "First email text...",
            "prediction": 0,
            "prediction_label": "HAM (Not Spam)"
        },
        {
            "email": "Second email text...",
            "prediction": 1,
            "prediction_label": "SPAM"
        }
    ]
}
```

### Application Status

**Endpoint**: `GET /status`

**Response**:
```json
{
    "success": true,
    "status": "Application is running",
    "model_info": {
        "status": "Model loaded",
        "model_type": "Pipeline",
        "pipeline_steps": 2
    }
}
```

## 📊 Model Details

### Algorithm
- **Classifier**: Multinomial Naive Bayes
- **Vectorizer**: TF-IDF (Term Frequency-Inverse Document Frequency)
- **Feature Extraction**: Up to 3000 features with bigrams

### Performance Metrics
- **Accuracy**: ~98.5%
- **Precision**: ~97.6%
- **Recall**: ~95.4%
- **F1-Score**: ~96.5%

### Dataset
- **Total Emails**: 5,574
- **Spam**: ~747 (13.4%)
- **Ham**: ~4,827 (86.6%)
- **Features**: Word frequencies and combinations

## 🔐 Security & Privacy

- Email content is **not stored** on the server
- Predictions are computed in-memory
- No external data transmission
- HTTPS ready (can be configured)

## 📝 Usage Examples

### Python Script
```python
from models.spam_model import SpamDetectionModel

# Load model
model = SpamDetectionModel('models/spam_detector.pkl')

# Single prediction
prediction, confidence = model.predict("Your email text here")
print(f"Prediction: {'SPAM' if prediction == 1 else 'HAM'}")
print(f"Confidence: {confidence * 100:.2f}%")

# Batch prediction
emails = ["Email 1", "Email 2", "Email 3"]
predictions = model.predict_batch(emails)
```

### cURL
```bash
# Single email
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"email": "Free money now! Click here"}'

# Batch emails
curl -X POST http://localhost:5000/predict_batch \
  -H "Content-Type: application/json" \
  -d '{"emails": ["Email 1", "Email 2", "Email 3"]}'
```

### JavaScript/Fetch
```javascript
// Single prediction
fetch('/predict', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({email: "Your email text"})
})
.then(r => r.json())
.then(data => console.log(data.prediction_label));
```

## 🐛 Troubleshooting

### Model Not Found Error
```
Error: Model not trained or loaded. Please train or load a model first.
```
**Solution**: Run `python train_model.py` to train the model

### Dataset Not Found Error
```
Error loading data: File not found
```
**Solution**: Ensure `spam.csv` is in the parent directory

### Port Already in Use
```
Address already in use
```
**Solution**: Use a different port:
```bash
# In app.py, change:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Import Errors
**Solution**: Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

## 📈 Performance Tips

1. **For Production**: Use Gunicorn or similar WSGI server
2. **Enable Caching**: Cache model predictions for common emails
3. **Load Balancing**: Scale across multiple workers
4. **Async Processing**: Use Celery for batch jobs

## 🔄 Development

### Adding Features
1. Fork/create new branch
2. Implement feature in appropriate module
3. Test with `train_model.py`
4. Update documentation

### Retraining Model
To retrain with new data:
```bash
# Update spam.csv
# Then run:
python train_model.py
```

## 📄 License

This project is open source and available under the MIT License.

## 👥 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest improvements
- Submit pull requests
- Improve documentation

## 📧 Contact & Support

For issues, questions, or suggestions, please open an issue in the repository.

## 🙏 Acknowledgments

- Dataset sourced from UCI Machine Learning Repository
- Built with scikit-learn and Flask communities
- Inspired by best practices in ML deployment

---

**Happy Email Detection! 📧✨**
