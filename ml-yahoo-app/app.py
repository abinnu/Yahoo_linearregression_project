from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__, template_folder='template')

model = joblib.load("model/linear.pkl")

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    try:
        open_price = float(request.form['open_price'])
        prediction = model.predict(np.array([[open_price]]))
        output = round(prediction[0], 2)
        return render_template('index.html', prediction_text=f"Predicted Close Price: ${output}")
    except Exception as e:
        return render_template('index.html', prediction_text="Error: " + str(e))

if __name__ == '__main__':
    app.run(debug=True)
