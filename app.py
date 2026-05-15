import numpy as np
import pandas as pd
from flask import Flask, request, render_template
from sklearn.preprocessing import LabelEncoder
import pickle
from datetime import datetime

app = Flask(__name__, template_folder='templates')

# Load the same dates used during model training so input dates are encoded consistently.
df_dates = pd.read_csv('BTC-USD.csv', usecols=['Date'])
le = LabelEncoder()
le.fit(df_dates['Date'].astype(str))

model = pickle.load(open('model.pkl', 'rb'))




@app.route('/')
def home():
    return render_template('index1.html')

@app.route('/predict',methods=['POST'])
def predict():
    '''
    For rendering results on HTML GUI
    '''
    form = request.form
    date_text = form.get('Date', '').strip()
    try:
        # Convert accepted date formats to the model's encoded date values
        try:
            date_obj = datetime.strptime(date_text, '%Y-%m-%d')
            date_str = date_obj.strftime('%Y-%m-%d')
        except ValueError:
            try:
                date_obj = datetime.strptime(date_text, '%d-%m-%Y')
                date_str = date_obj.strftime('%Y-%m-%d')
            except ValueError:
                date_str = date_text

        if date_str in le.classes_:
            date_encoded = int(le.transform([date_str])[0])
        else:
            return render_template('index1.html', prediction_text='Date not found in dataset. Use YYYY-MM-DD format and a valid dataset date.')

        numeric_fields = ['Open', 'High', 'Low', 'Close', 'Adj Close']
        float_values = [float(form.get(name, '').strip()) for name in numeric_fields]
        final_features = np.array([date_encoded] + float_values).reshape(1, -1)
        prediction = model.predict(final_features)
        output = round(float(prediction[0]), 1)
        return render_template('index1.html', prediction_text='Value : {}'.format(output))
    except ValueError:
        return render_template('index1.html', prediction_text='Invalid input. Enter date as YYYY-MM-DD and numeric values for prices.')

if __name__ == "__main__":
    app.debug=True
    app.run(host='0.0.0.0',port=5000)
