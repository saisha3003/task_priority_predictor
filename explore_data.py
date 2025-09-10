import pandas as pd

# Load dataset
df = pd.read_csv('task_scheduling_dataset.csv')

# Quick overview
print(df.shape)
print(df.info())
print(df.head())

# Check distribution of priority
print(df['Priority'].value_counts())
