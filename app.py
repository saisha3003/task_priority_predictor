from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
import joblib

app = Flask(__name__)
CORS(app)  # This enables CORS for all routes

# Load trained model and encoders
model = joblib.load('priority_model.pkl')
le_priority = joblib.load('le_priority.pkl')
le_category = joblib.load('le_category.pkl')
le_status = joblib.load('le_status.pkl')
le_daypart = joblib.load('le_daypart.pkl')

@app.route('/predict_priority', methods=['POST'])
def predict_priority():
    data = request.json
    df = pd.DataFrame([data])
    df['Category_Label'] = le_category.transform(df['Category'])
    df['Status_Label'] = le_status.transform(df['Completion_Status'])
    df['Day_Part_Label'] = le_daypart.transform(df['Day_Part'])
    df['Time_Left'] = df['Deadline_Days'] - df['Created_Days_Ago']
    features = ['Category_Label', 'Status_Label', 'Day_Part_Label', 'Deadline_Days',
                'Created_Days_Ago', 'Time_Left', 'Estimated_Duration_Hours', 'Dependencies',
                'User_Preference_Score', 'Historical_Completion_Rate']
    pred_label = model.predict(df[features])[0]
    pred_priority = le_priority.inverse_transform([pred_label])[0]
    return jsonify({'predicted_priority': pred_priority})

if __name__ == '__main__':
    app.run(debug=True)
