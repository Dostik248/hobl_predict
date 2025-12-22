
# COPD (Chronic Obstructive Pulmonary Disease) Diagnostic Web Application

## Project Overview
This is a web application built with the Flask framework designed to assess the risk of COPD (Chronic Obstructive Pulmonary Disease) based on 8 key indicators. The application collects basic demographic information and health status data from users and calculates risk levels using a specialized algorithm.

## Installation Steps

### Requirements
- Python 3.7+
- Flask
- Bootstrap 5

### Installation
1. Clone the repository or download the files
```bash
git clone [repository-url]
cd copd-diagnostic-tool
```

2. Create and activate virtual environment
```bash
python -m venv venv
# For Windows:
venv\Scripts\activate
# For Mac/Linux:
source venv/bin/activate
```

3. Install required packages
```bash
pip install flask
```

4. Run the application
```bash
python app.py
```

5. Navigate to the following address in your browser
```
http://localhost:5000
```

## File Structure
```
copd-diagnostic-tool/
│
├── app.py              # Main Flask application
├── templates/
│   └── index.html      # Main HTML page
└── static/
    └── style.css       # CSS file (if available)
```

## Usage

### Main Features
1. **User Data Input**
   - Age (40-70+)
   - Cigarettes per day
   - Smoking duration (years)
   - Weight (kg)
   - Height (cm)
   - Exposure to poor air quality
   - Cough with phlegm without cold
   - Morning phlegm
   - Shortness of breath
   - Allergies

2. **Risk Assessment Algorithm**
   - Age-based score (0-10)
   - Pack-years calculation (0-7)
   - BMI calculation (-)
   - Additional symptoms score (0-4 each)

3. **Result Display**
   - Total score (0-30+)
   - Risk level:
     - ≥17 points: "High probability of COPD"
     - <17 points: "Check for other diseases"

### Algorithm Details
```python
def copd_risk(age, cigarettes_per_day, smoking_years, weight, height, ...):
    """
    Calculation steps:
    1. Age score (based on age range)
    2. Pack-years calculation: (cigarettes_per_day/20) * smoking_years
    3. BMI calculation: weight / (height/100)^2
    4. Additional symptoms scores
    """
```

## Technical Specifications

### Main Libraries
- **Flask**: Web framework
- **Bootstrap 5**: Frontend design
- **HTML5/CSS3**: Page structure and styling

### Security Measures
- Form validation
- Input sanitization
- Error handling

## About COPD
COPD (Chronic Obstructive Pulmonary Disease) is a progressive respiratory disease primarily caused by smoking. Main symptoms include:
- Chronic cough with phlegm
- Shortness of breath
- Frequent respiratory infections

## Important Notes
1. This application is intended for preliminary screening only
2. Consultation with a specialist physician is necessary for accurate diagnosis
3. All data is handled with confidentiality
4. The algorithm is developed based on medical literature

## Development Opportunities
- [ ] User accounts
- [ ] Result history storage
- [ ] Statistical analysis
- [ ] Mobile application
- [ ] Multi-language support

## Author
© 2025 COPD Diagnostic Web Application
- Developer: [Your Name]
- Medical Consultant: [If available]

## License
This project is distributed under the MIT License. See LICENSE file for details.

## Contact
For questions and suggestions: [your-email-address]

---
**Disclaimer:** This application is not intended to provide medical advice or diagnose diseases. Always consult a qualified healthcare professional for any health concerns.
