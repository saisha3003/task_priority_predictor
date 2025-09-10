import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, accuracy_score
import joblib

print("Loading dataset...")
df = pd.read_csv('task_scheduling_dataset.csv')

print("Creating features...")
df['Time_Left'] = df['Deadline_Days'] - df['Created_Days_Ago']

print("Encoding categorical variables...")
le_priority = LabelEncoder()
df['Priority_Label'] = le_priority.fit_transform(df['Priority'])

le_category = LabelEncoder()
df['Category_Label'] = le_category.fit_transform(df['Category'])

le_status = LabelEncoder()
df['Status_Label'] = le_status.fit_transform(df['Completion_Status'])

le_daypart = LabelEncoder()
df['Day_Part_Label'] = le_daypart.fit_transform(df['Day_Part'])

features = ['Category_Label', 'Status_Label', 'Day_Part_Label', 'Deadline_Days',
            'Created_Days_Ago', 'Time_Left', 'Estimated_Duration_Hours', 'Dependencies',
            'User_Preference_Score', 'Historical_Completion_Rate']

X = df[features]
y = df['Priority_Label']

print("Splitting dataset...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

print("Training model...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("Evaluating model...")
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

print("Saving model and encoders...")
joblib.dump(model, 'priority_model.pkl')
joblib.dump(le_priority, 'le_priority.pkl')
joblib.dump(le_category, 'le_category.pkl')
joblib.dump(le_status, 'le_status.pkl')
joblib.dump(le_daypart, 'le_daypart.pkl')

print("Done! Model and encoders saved.")
