import joblib
from flask import Flask, request, render_template, jsonify
import numpy as np
import pandas as pd

# 1. Load the model globally when the application starts
MODEL_PATH = 'model/finalized_model.pkl' # Replace with your model file path
try:
    model = joblib.load(MODEL_PATH)
    print("Model loaded successfully.")
except FileNotFoundError:
    print(f"Error: Model file not found at {MODEL_PATH}")
    exit(1)
except Exception as e:
    print(f"Error loading model: {e}")
    exit(1)

# 2. Initialize the Flask application
app = Flask(__name__)

# 3. Define routes that use the already loaded model
@app.route("/hello")
def hello_world():
    return "Hello World!"

@app.route('/')
def man():
    return render_template('home.html')

@app.route("/invest", methods=['POST'])
def home():
    data1 = request.form['symbol_encoded']
    data2 = request.form['mos_price']
    data3 = request.form['full_price']
    data4 = request.form['curr_price']
    data5 = request.form['this_qty']
    data6 = request.form['this_price']
    data7 = request.form['days_since_reference']
    data8 = request.form['tot_qty']
    data9 = request.form['tot_avg_price']
    data10 = request.form['remn_ex_this_qty']
    data11 = request.form['remn_ex_this_avg_price']
    print(f'data1: {data1}, data2: {data2}, data3: {data3}, data4: {data4}')
    arr = np.array([[data1, data2, data3, data4,data5,data6,data7,data8,data9,data10,data11]])
    print(f'arr: {arr}')
    # Convert the numpy array to a pandas DataFrame and add feature names
    feature_names = ['Symbol_Encoded', 'MOS price', 'Full price', 'Current price', 'this_qty',
       'this_price', 'days_since_reference', 'tot_qty', 'tot_avg_price',
       'remn_ex_this_qty', 'remn_ex_this_avg_price']
    df = pd.DataFrame(arr, columns=feature_names)
    numpy_arr = df.to_numpy()
    predicted_action = model.predict(df)
    print(f'predicted_action: {predicted_action}')
    predicted_action_string = predicted_action[0]
    print(f'predicted_action_string: {predicted_action_string}')
    return render_template('home.html', data=arr, predicted_action_string=predicted_action_string)


# 4. Run the app (use a production server for deployment)
if __name__ == "__main__":
    app.run(debug=True)