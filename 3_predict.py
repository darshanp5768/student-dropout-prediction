# This asks the computer to guess about new students
import joblib

# Load our smart computer brain
model = joblib.load("model/dropout_model.joblib")

# New students we want to check
new_students = [
    {"name": "Riley", "grades": 88, "absences": 3},
    {"name": "Jordan", "grades": 35, "absences": 18}
]

# Ask the computer about each student
for student in new_students:
    prediction = model.predict([[student["grades"], student["absences"]]])
    result = "might dropout" if prediction[0] == 1 else "probably won't dropout"
    print(f"{student['name']} ({student['grades']} grade, {student['absences']} absences): {result}")