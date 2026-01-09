# This gets our student data ready
import pandas as pd
import os  # Added to handle folder creation

# Create the data folder if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Simple student data
students = [
    {"name": "Alex", "grades": 85, "absences": 2, "dropout": 0},
    {"name": "Jamie", "grades": 45, "absences": 15, "dropout": 1},
    {"name": "Taylor", "grades": 78, "absences": 5, "dropout": 0},
    {"name": "Morgan", "grades": 30, "absences": 20, "dropout": 1},
    {"name": "Casey", "grades": 92, "absences": 1, "dropout": 0}
]

# Make a data table
df = pd.DataFrame(students)

# Save to CSV
df.to_csv("data/student_data.csv", index=False)
print("Student data saved!")