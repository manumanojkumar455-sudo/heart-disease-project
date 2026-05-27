# app.py - Main Flask application

from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load model and scaler
model = pickle.load(open('model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

# Home page
@app.route('/')
def home():
    return render_template('index.html')

# About page
@app.route('/about')
def about():
    return render_template('about.html')

# Prediction form page
@app.route('/predict')
def predict():
    return render_template('predict.html')

# Model info page
@app.route('/model_info')
def model_info():
    return render_template('model_info.html')

# Contact page
@app.route('/contact')
def contact():
    return render_template('contact.html')

# Handle prediction form submission
@app.route('/result', methods=['POST'])
def result():
    try:
        # Get all form values
        age      = float(request.form['age'])
        sex      = float(request.form['sex'])
        cp       = float(request.form['cp'])
        trestbps = float(request.form['trestbps'])
        chol     = float(request.form['chol'])
        fbs      = float(request.form['fbs'])
        restecg  = float(request.form['restecg'])
        thalach  = float(request.form['thalach'])
        exang    = float(request.form['exang'])
        oldpeak  = float(request.form['oldpeak'])
        slope    = float(request.form['slope'])
        ca       = float(request.form['ca'])
        thal     = float(request.form['thal'])

        # Create input array
        features = np.array([[age, sex, cp, trestbps, chol,
                               fbs, restecg, thalach, exang,
                               oldpeak, slope, ca, thal]])

        # Scale the features
        features_scaled = scaler.transform(features)

        # Make prediction
        prediction = model.predict(features_scaled)[0]
        probability = model.predict_proba(features_scaled)[0]

        # Prepare result
        if prediction == 1:
            result_text = "HIGH RISK"
            result_class = "high-risk"
            message = "Please consult a cardiologist immediately."
            prob = round(probability[1] * 100, 2)
        else:
            result_text = "LOW RISK"
            result_class = "low-risk"
            message = "Keep maintaining a healthy lifestyle!"
            prob = round(probability[0] * 100, 2)

        return render_template('result.html',
                               result=result_text,
                               result_class=result_class,
                               message=message,
                               probability=prob,
                               age=int(age))
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == '__main__':
    app.run(debug=False)