// static/js/app.js
document.addEventListener('DOMContentLoaded', function() {
    // DOM Elements
    const predictBtn = document.getElementById('predict-btn');
    const gradesInput = document.getElementById('grades');
    const gradesValue = document.getElementById('grades-value');
    const absencesInput = document.getElementById('absences');
    const studentNameInput = document.getElementById('student-name');
    const resultContainer = document.getElementById('result-container');
    const studentNameDisplay = document.getElementById('student-name-display');
    const riskMeterFill = document.querySelector('.meter-fill');
    const interpretationDiv = document.getElementById('interpretation');
    const suggestionsList = document.getElementById('suggestions-list');
    const buttonLoader = document.querySelector('.button-loader');
    const buttonText = document.querySelector('.button-text');

    // Update grades value display
    gradesInput.addEventListener('input', function() {
        gradesValue.textContent = this.value;
    });

    // Prediction button click handler
    predictBtn.addEventListener('click', async function() {
        // Validate inputs
        if (!studentNameInput.value.trim()) {
            alert('Please enter student name');
            return;
        }

        if (absencesInput.value < 0) {
            alert('Absences cannot be negative');
            return;
        }

        // Show loading state
        predictBtn.disabled = true;
        buttonLoader.classList.remove('hidden');
        buttonText.textContent = 'Analyzing...';

        try {
            // Prepare data
            const data = {
                grades: gradesInput.value,
                absences: absencesInput.value
            };

            // Make API call
            const response = await fetch('/predict', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            });

            const result = await response.json();

            if (response.status !== 200) {
                throw new Error(result.error || 'Prediction failed');
            }

            // Display results
            displayResults(result);
            
        } catch (error) {
            alert(error.message);
        } finally {
            // Reset button state
            predictBtn.disabled = false;
            buttonLoader.classList.add('hidden');
            buttonText.textContent = 'Analyze Student';
        }
    });

    function displayResults(result) {
        // Set student name
        studentNameDisplay.textContent = studentNameInput.value.trim();
        
        // Set risk meter (animate with anime.js)
        const riskPercentage = result.probability * 100;
        riskMeterFill.style.width = `${riskPercentage}%`;
        
        anime({
            targets: riskMeterFill,
            width: `${riskPercentage}%`,
            duration: 1000,
            easing: 'easeOutElastic'
        });
        
        // Set interpretation
        interpretationDiv.innerHTML = `
            <h3>Risk Assessment</h3>
            <p>${result.interpretation.message}</p>
        `;
        
        // Set suggestions
        suggestionsList.innerHTML = '';
        result.interpretation.suggestions.forEach(suggestion => {
            const li = document.createElement('li');
            li.textContent = suggestion;
            suggestionsList.appendChild(li);
        });
        
        // Show result container with animation
        resultContainer.classList.remove('hidden');
        setTimeout(() => {
            resultContainer.classList.add('visible');
            anime({
                targets: '#result-container',
                opacity: [0, 1],
                translateY: [20, 0],
                duration: 800,
                easing: 'easeOutExpo'
            });
        }, 100);
    }
});