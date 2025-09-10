# Smart Task Assistant - AI-Powered Task Priority Prediction

An intelligent personal assistant that uses machine learning to predict task priorities and assist with efficient task scheduling.

---

## Features

- Flask REST API backend for task priority prediction
- ML model trained on a task scheduling dataset
- Two available frontends:
  - Modern HTML/JavaScript frontend (`index.html`)
  - Interactive Streamlit app (`frontend.py`)
- Real-time API communication with CORS enabled
- Easy to extend, customize, and deploy

---

## Project Structure

task_priority_predictor/
├── app.py # Flask backend API
├── preprocess_train.py # Data preprocessing and model training
├── frontend.py # Optional Streamlit frontend
├── index.html # HTML/JS frontend
├── create_dataset.py # Optional dataset creation script
├── explore_data.py # Optional data exploration script
├── requirements.txt # Python dependencies
├── README.md # This file
├── data/
│ └── task_scheduling_dataset.csv # Sample dataset
├── models/ # (Excluded in repo) Saved model and encoders (.pkl files)
---

## Setup & Installation

1. **Clone the repository:**

git clone https://github.com/<your-username>/<your-repo-name>.git
cd task_priority_predictor

2. **Install the dependencies:**
pip install -r requirements.txt


3. **Train the model (optional):**

Run training script to generate model and encoder files if not included:

python preprocess_train.py


4. **Start the Flask API backend:**

python app.py


5. **Launch the frontend:**

- **HTML/JavaScript frontend:**

  Serve the folder using Python's HTTP server (important for API requests to work):

  ```
  python -m http.server 8000
  ```

  Open your browser and navigate to:

  ```
  http://localhost:8000/index.html
  ```

- **Streamlit frontend (optional):**

  ```
  streamlit run frontend.py
  ```

---

## API Details

- **Endpoint:** `POST /predict_priority`
- **Content-Type:** `application/json`
- **Sample request body:**

{
"Category": "Work",
"Completion_Status": "Pending",
"Day_Part": "Morning",
"Deadline_Days": 30,
"Created_Days_Ago": 5,
"Estimated_Duration_Hours": 2.5,
"Dependencies": 0,
"User_Preference_Score": 0.8,
"Historical_Completion_Rate": 0.95
}


- **Sample response:**
{
"predicted_priority": "Medium"
}

## Notes

- Model and encoder `.pkl` files are excluded from the GitHub repo due to size. Use the training script to generate them locally.
- Ensure CORS is enabled in your Flask app (`flask-cors` package) for frontend API calls.
- Always serve the HTML frontend over HTTP server to avoid CORS/security issues in browsers.
- Modify and extend the system as needed to suit your task management workflow.
