from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import joblib
import nltk
from text_processor import text_process

nltk.download('stopwords', quiet=True)

app = Flask(__name__)
CORS(app)

model = joblib.load('model/fake_review_model.pkl')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    review_text = data['review']
    prediction = model.predict([review_text])[0]
    if prediction == 'OR':
        result = 'REAL'
        message = 'This review appears to be GENUINE ✅'
    else:
        result = 'FAKE'
        message = 'This review appears to be FAKE ❌'
    return jsonify({
        'prediction': result,
        'message': message
    })

if __name__ == '__main__':
    app.run(debug=True)