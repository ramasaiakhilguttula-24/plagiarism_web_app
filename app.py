import sys
import os
import re

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from flask import Flask, render_template, request, jsonify
from flask_cors import CORS

# ====== ML / Similarity Imports ======
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Code plagiarism module
from code_plagiarism.simple_code_compare import calculate_code_similarity

# ====== Flask App Setup ======
app = Flask(__name__)
CORS(app)

# ====== TEXT SIMILARITY (DOCUMENT LEVEL) ======
def calculate_text_similarity(text1, text2):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([text1, text2])
    similarity = cosine_similarity(vectors[0], vectors[1])
    return similarity[0][0] * 100


# ====== SENTENCE LEVEL SIMILARITY ======
def sentence_level_similarity(text1, text2, threshold=0.7):
    sentences1 = re.split(r'(?<=[.!?])\s+', text1)
    sentences2 = re.split(r'(?<=[.!?])\s+', text2)

    results = []
    vectorizer = TfidfVectorizer()

    if not sentences2:
        return results

    for s1 in sentences1:
        if len(s1.strip()) < 5:
            continue

        vectors = vectorizer.fit_transform([s1] + sentences2)
        similarities = cosine_similarity(vectors[0:1], vectors[1:])[0]

        max_similarity = float(max(similarities)) if len(similarities) > 0 else 0

        results.append({
            "sentence": s1,
            "similarity": round(max_similarity * 100, 2),
            "copied": max_similarity >= threshold
        })

    return results


# ====== HTML ROUTES ======
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/check', methods=['POST'])
def check_plagiarism():
    text_file1 = request.files.get('text_file1')
    text_file2 = request.files.get('text_file2')
    code_file1 = request.files.get('code_file1')
    code_file2 = request.files.get('code_file2')

    if not all([text_file1, text_file2, code_file1, code_file2]):
        return "Error: Please upload all required files."

    text1 = text_file1.read().decode('utf-8', errors="ignore")
    text2 = text_file2.read().decode('utf-8', errors="ignore")
    code1 = code_file1.read().decode('utf-8', errors="ignore")
    code2 = code_file2.read().decode('utf-8', errors="ignore")

    text_similarity = calculate_text_similarity(text1, text2)
    code_similarity = calculate_code_similarity(code1, code2)

    return render_template(
        'result.html',
        text_similarity=round(text_similarity, 2),
        code_similarity=round(code_similarity, 2)
    )


# ====== REACT API ROUTE ======
@app.route("/api/check", methods=["POST"])
def check_plagiarism_api():
    text_file1 = request.files.get("text1")
    text_file2 = request.files.get("text2")
    code_file1 = request.files.get("code1")
    code_file2 = request.files.get("code2")

    text_similarity = 0
    code_similarity = 0
    sentence_results = []

    if text_file1 and text_file2:
        t1 = text_file1.read().decode("utf-8", errors="ignore")
        t2 = text_file2.read().decode("utf-8", errors="ignore")

        text_similarity = calculate_text_similarity(t1, t2)
        sentence_results = sentence_level_similarity(t1, t2)

    if code_file1 and code_file2:
        c1 = code_file1.read().decode("utf-8", errors="ignore")
        c2 = code_file2.read().decode("utf-8", errors="ignore")

        code_similarity = calculate_code_similarity(c1, c2)

    return jsonify({
        "text_similarity": round(text_similarity, 2),
        "code_similarity": round(code_similarity, 2),
        "sentence_results": sentence_results
    })


# ====== RUN SERVER ======
if __name__ == '__main__':
    app.run(debug=True)
