# This makes a simple website to check students
from flask import Flask, request, render_template_string
import joblib
import os

app = Flask(__name__)

# Check if model exists before loading
try:
    if not os.path.exists("model/dropout_model.joblib"):
        raise FileNotFoundError("Model file not found. Please train the model first.")
    model = joblib.load("model/dropout_model.joblib")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        # Error handling for form data
        try:
            # Get info from the form with validation
            name = request.form.get("name", "").strip()
            if not name:
                raise ValueError("Please enter a name")
            
            try:
                grades = float(request.form.get("grades", 0))
                if not (0 <= grades <= 100):
                    raise ValueError("Grades must be between 0 and 100")
            except ValueError:
                raise ValueError("Please enter a valid number for grades")
            
            try:
                absences = int(request.form.get("absences", 0))
                if absences < 0:
                    raise ValueError("Absences cannot be negative")
            except ValueError:
                raise ValueError("Please enter a whole number for absences")
            
            if model is None:
                raise RuntimeError("Prediction model is not available")
            
            # Make prediction (corrected the input shape)
            prediction = model.predict([[grades, absences]])
            result = "might dropout" if prediction[0] == 1 else "probably won't dropout"
            
            return render_template_string('''
                <h1>Result for {{ name }}</h1>
                <p>With grades of {{ grades }} and {{ absences }} absences:</p>
                <h2>{{ name }} {{ result }}!</h2>
                <a href="/">Check another student</a>
            ''', name=name, grades=grades, absences=absences, result=result)
            
        except Exception as e:
            error_message = str(e)
            return render_template_string('''
                <h1>Error</h1>
                <p style="color: red;">{{ error }}</p>
                <a href="/">Try again</a>
            ''', error=error_message)
    
    # GET request - show the form
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Dropout Checker</title>
            <style>
                body { font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px; }
                form { background: #f5f5f5; padding: 20px; border-radius: 8px; }
                input, button { padding: 8px; margin: 5px 0; }
                button { background: #4CAF50; color: white; border: none; cursor: pointer; }
            </style>
        </head>
        <body>
            <h1>Student Dropout Checker</h1>
            <form method="POST">
                <p>Name: <input type="text" name="name" required></p>
                <p>Average Grades (0-100): <input type="number" name="grades" min="0" max="100" required></p>
                <p>Absences: <input type="number" name="absences" min="0" required></p>
                <button type="submit">Check Student</button>
            </form>
        </body>
        </html>
    ''')

@app.route('/test')
def test():
    return "App is working!"

if __name__ == "__main__":
    # Create model directory if it doesn't exist
    os.makedirs("model", exist_ok=True)
    app.run(debug=True, host='0.0.0.0', port=5000)