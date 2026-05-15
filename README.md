# Fake Review Detection

A machine learning project that detects whether a product review is real or fake.

## Tech Stack
- Python
- scikit-learn (SVM model)
- Flask (backend)
- HTML CSS JavaScript (frontend)
- NLTK (text preprocessing)

## How it works
1. User enters a review on the webpage
2. Frontend sends it to the Flask backend
3. Backend passes it through the trained SVM model
4. Result is displayed — Real or Fake

## Model
- Algorithm: Support Vector Machine (SVM)
- Accuracy: ~88%
- Dataset: 40,000 reviews (20k real + 20k fake)

## How to run
1. Install dependencies: pip3 install -r requirements.txt
2. Run the server: python3 app.py
3. Open browser: http://127.0.0.1:5000