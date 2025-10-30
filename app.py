"""
Flask web app for Chemistry Grader.
"""

import os
import tempfile
from flask import Flask, request, render_template_string
from src.grader import ChemistryGrader

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = tempfile.gettempdir()

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Chemistry Assignment Grader</title>
</head>
<body>
    <h1>Analytical Chemistry Assignment Grader</h1>
    <p>Upload images of the reference answer and student assignment.</p>
    <form method="post" enctype="multipart/form-data">
        <label for="reference_image">Reference Answer Image:</label><br>
        <input type="file" name="reference_image" accept="image/*" required><br><br>
        <label for="student_image">Student Answer Image:</label><br>
        <input type="file" name="student_image" accept="image/*" required><br><br>
        <input type="submit" value="Grade">
    </form>
    {% if error %}
    <p style="color:red;">{{ error }}</p>
    {% endif %}
    {% if score is not none %}
    <h2>Results</h2>
    <p><strong>Score: {{ score }}/100</strong></p>
    <p><strong>Deductions:</strong></p>
    <ul>
    {% for ded in deductions %}
        <li>{{ ded }}</li>
    {% endfor %}
    </ul>
    <p><strong>Analysis:</strong> {{ analysis }}</p>
    <p><strong>Suggestions:</strong></p>
    <ul>
    {% for sug in suggestions %}
        <li>{{ sug }}</li>
    {% endfor %}
    </ul>
    {% endif %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    score = None
    deductions = []
    analysis = ""
    suggestions = []
    error = None
    
    if request.method == 'POST':
        ref_file = request.files.get('reference_image')
        stu_file = request.files.get('student_image')
        
        if not ref_file or not stu_file:
            error = "Both images are required."
        else:
            # Save files temporarily
            ref_path = os.path.join(app.config['UPLOAD_FOLDER'], 'ref_' + ref_file.filename)
            stu_path = os.path.join(app.config['UPLOAD_FOLDER'], 'stu_' + stu_file.filename)
            ref_file.save(ref_path)
            stu_file.save(stu_path)
            
            try:
                grader = ChemistryGrader(ref_path, stu_path)
                score, deductions, analysis, suggestions = grader.grade()
            except Exception as e:
                error = str(e)
            finally:
                # Clean up
                if os.path.exists(ref_path):
                    os.remove(ref_path)
                if os.path.exists(stu_path):
                    os.remove(stu_path)
    
    return render_template_string(HTML_TEMPLATE, 
                                  score=score, 
                                  deductions=deductions, 
                                  analysis=analysis, 
                                  suggestions=suggestions,
                                  error=error)

if __name__ == '__main__':
    app.run(debug=True)