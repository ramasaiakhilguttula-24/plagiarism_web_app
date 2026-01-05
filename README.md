# 🔍 Plagiarism Detection System (Text & Code)

A **full-stack plagiarism detection web application** that analyzes **text documents and source code files** to identify similarity using **Natural Language Processing (NLP)** and **algorithmic comparison techniques**.  
The system provides **visual analytics**, **sentence-level plagiarism detection**, and a **modern user interface** for clear understanding and demonstration.

---

## 🚀 Features

### ✅ Text Plagiarism Detection
- Calculates similarity using **TF-IDF + Cosine Similarity**
- Detects **sentence-level plagiarism**
- Highlights copied content clearly:
  - 🔴 Red → Copied sentences
  - 🟢 Green → Original content

### ✅ Code Plagiarism Detection
- Detects logical similarity even after:
  - Variable renaming
  - Formatting changes
- Language-independent logic comparison

### 📊 Visual Representation
- Doughnut charts for:
  - Text similarity percentage
  - Code similarity percentage
- Easy-to-understand results in a separate page

### 🌐 Modern UI
- Built with **React**
- Smooth animations using **Framer Motion**
- Clean and responsive design

### 🔐 Secure & Scalable Backend
- Flask REST API
- CORS-enabled secure communication
- Ready for future expansion (database, login system)

---

## 🛠️ Tech Stack

### Frontend
- React.js
- React Router
- Chart.js
- Framer Motion
- CSS

### Backend
- Flask
- Flask-CORS
- Scikit-learn
- Python

### Algorithms Used
- TF-IDF Vectorization
- Cosine Similarity
- Sentence-Level Similarity Analysis

---

## 📂 Project Structure

plagiarism_web_app/
│
├── backend/
│ ├── app.py
│ ├── code_plagiarism/
│ │ └── simple_code_compare.py
│
├── frontend/
│ ├── src/
│ │ ├── App.js
│ │ ├── Results.js
│ │ ├── Results.css
│ │ └── index.js
│── README.md


---

## ⚙️ Installation & Setup

### 🔹 Backend Setup (Flask)

``bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install flask flask-cors scikit-learn
python app.py


Server runs at:

http://127.0.0.1:5000

🔹 Frontend Setup (React)
cd frontend
npm install
npm start


Frontend runs at:

http://localhost:3000

🧪 How to Use

Upload:

2 Text files

2 Code files

Click Analyze Plagiarism

View results in a new page:

Doughnut charts

Similarity percentages

Highlighted copied sentences

📸 Output Preview

📊 Text Similarity Doughnut Chart

📊 Code Similarity Doughnut Chart

🔴 Copied sentences highlighted clearly

📈 Percentage-based analysis

🎯 Use Cases

Academic plagiarism checking

College mini & major projects

Assignment verification

Code originality verification

NLP & ML demonstrations

🔮 Future Enhancements

User authentication

PDF & DOCX file support

Online database plagiarism checking

Report generation (PDF)

AI-based semantic similarity (BERT)

👨‍💻 Author

Guttula Akhil
B.Tech (CSE – Lateral Entry)
Passionate about Full Stack Development & AI
