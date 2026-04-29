from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

def calculate_score(resume_text, job_desc):
    # This logic compares the words in the resume vs the job description
    content = [resume_text, job_desc]
    cv = TfidfVectorizer()
    matrix = cv.fit_transform(content)
    similarity_matrix = cosine_similarity(matrix)
    # Get the percentage match
    match_percentage = similarity_matrix[0][1] * 100
    return round(match_percentage, 2)

@app.route('/', methods=['GET', 'POST'])
def index():
    score = None
    if request.method == 'POST':
        resume = request.form['resume']
        job_description = request.form['job_desc']
        score = calculate_score(resume, job_description)
    return render_template('index.html', score=score)

if __name__ == "__main__":
    app.run(debug=True)