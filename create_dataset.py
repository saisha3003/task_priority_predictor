import pandas as pd
import numpy as np
import random

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

# Define number of samples
num_samples = 600

# Define possible categories
categories = ['Work', 'Personal', 'Health', 'Urgent', 'Finance', 'Education', 'Leisure']
priority_levels = ['Low', 'Medium', 'High', 'Critical']
day_parts = ['Morning', 'Afternoon', 'Evening', 'Night']
status = ['Pending', 'Completed', 'In Progress']

# Generate synthetic task data
data = {
    'Task_ID': [f'TSK{i:04d}' for i in range(1, num_samples+1)],
    'Task_Name': [f'Task_{i}' for i in range(1, num_samples+1)],
    'Description': [f'This is a description of task number {i}' for i in range(1, num_samples+1)],
    'Category': np.random.choice(categories, num_samples),
    'Priority': np.random.choice(priority_levels, num_samples, p=[0.3, 0.4, 0.2, 0.1]),
    'Deadline_Days': np.random.randint(1, 60, num_samples),
    'Estimated_Duration_Hours': np.random.uniform(0.5, 8, num_samples).round(2),
    'Dependencies': np.random.randint(0, 5, num_samples),
    'Completion_Status': np.random.choice(status, num_samples),
    'User_Preference_Score': np.random.uniform(0, 1, num_samples).round(2),
    'Day_Part': np.random.choice(day_parts, num_samples),
    'Created_Days_Ago': np.random.randint(0, 30, num_samples),
    'Historical_Completion_Rate': np.random.uniform(0.5, 1.0, num_samples).round(2),
}

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV file
df.to_csv('task_scheduling_dataset.csv', index=False)

print(f"Dataset created successfully!")
print(f"Shape: {df.shape}")
print(f"File saved as: task_scheduling_dataset.csv")
print("\nFirst 5 rows:")
print(df.head())
