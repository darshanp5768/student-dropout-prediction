# This teaches the computer about dropouts
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os  # Added for directory handling

def train_model():
    try:
        # Create model directory if it doesn't exist
        os.makedirs("model", exist_ok=True)
        
        # 1. Load our student data
        students = pd.read_csv("data/student_data.csv")
        
        # 2. Prepare the data - ensure correct column names and data types
        if not all(col in students.columns for col in ["grades", "absences", "dropout"]):
            raise ValueError("CSV file is missing required columns")
            
        X = students[["grades", "absences"]]  # Features
        y = students["dropout"]               # Target
        
        # 3. Create and train the model with better parameters
        model = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            max_depth=3
        )
        model.fit(X, y)
        
        # 4. Save the trained model
        joblib.dump(model, "model/dropout_model.joblib")
        print("✅ Model trained and saved successfully!")
        
        # Print some basic info
        print(f"\nModel trained on {len(students)} students")
        print("Feature importance:")
        for name, importance in zip(X.columns, model.feature_importances_):
            print(f"- {name}: {importance:.2f}")
            
        return model
            
    except FileNotFoundError:
        print("❌ Error: data/student_data.csv not found. Run 1_get_data.py first!")
    except Exception as e:
        print(f"❌ An error occurred: {str(e)}")

if __name__ == "__main__":
    train_model()