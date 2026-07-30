# 🤖 AI-Powered Resume Screening System

An AI-powered Resume Screening and Applicant Tracking System (ATS) that automatically analyzes resumes, predicts the most suitable job role, compares resumes against job descriptions, and provides ATS match scores along with skill gap analysis using Machine Learning and Natural Language Processing.

---

## 📌 Project Overview

Recruiters often receive hundreds of resumes for a single job opening, making manual screening time-consuming. This project automates the initial screening process by leveraging Machine Learning techniques to analyze resumes and compare them with job descriptions.

The system predicts the candidate's job role, calculates an ATS compatibility score, identifies matched and missing skills, and provides hiring recommendations through an interactive Streamlit application.

---

## ✨ Features

* 📄 Upload Resume (PDF)
* 📝 Paste Resume Text
* 💼 Predict Candidate Job Role
* 🎯 Display Top 3 Suitable Job Roles
* 📊 ATS Match Score
* 🧠 Skill Match Analysis
* ✅ Matched Skills
* ❌ Missing Skills
* 📈 Interactive Skill Distribution Chart
* 💡 Skill Recommendations
* 👨‍💼 Candidate Summary
* 📌 Hiring Recommendation
* 🌐 Simple and Interactive Streamlit UI

---

## 🛠️ Tech Stack

| Category           | Technology            |
| ------------------ | --------------------- |
| Language           | Python                |
| Framework          | Streamlit             |
| Machine Learning   | Scikit-learn          |
| NLP                | TF-IDF Vectorization  |
| Model              | Logistic Regression   |
| Similarity         | Cosine Similarity     |
| PDF Processing     | pdfplumber            |
| Data Visualization | Plotly                |
| Dataset            | Custom Resume Dataset |

---

## 📂 Project Structure

```text
AI-Powered-Resume-Screening-System/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
├── data/
│   └── resume_dataset.csv
│
├── model/
│   ├── model.pkl
│   └── tfidf.pkl
│
├── modules/
│   ├── analyzer.py
│   ├── matcher.py
│   ├── pdf_parser.py
│   ├── predictor.py
│   ├── recommendation.py
│   └── skills.py
│
└── uploads/
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/mohammedasma731/AI-Powered-Resume-Screening-System.git
```

Move into the project directory:

```bash
cd AI-Powered-Resume-Screening-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 🚀 How It Works

1. Upload a candidate's resume in PDF format.
2. Extract text from the resume.
3. Predict the candidate's job role using a trained Machine Learning model.
4. Paste the job description.
5. Compare the resume with the job description using Cosine Similarity.
6. Calculate:

   * ATS Match Score
   * Skill Match Score
   * Matched Skills
   * Missing Skills
7. Display hiring recommendations and suitable job roles.

---

## 🧠 Machine Learning Workflow

* Resume Text Extraction
* Text Preprocessing
* TF-IDF Vectorization
* Logistic Regression Classification
* Cosine Similarity for ATS Matching
* Skill Extraction
* Recommendation Generation

---

## 📊 Sample Output

The application provides:

* Predicted Job Role
* ATS Match Percentage
* Skill Match Percentage
* Candidate Summary
* Matched Skills
* Missing Skills
* Skill Recommendations
* Hiring Recommendation
* Interactive Pie Chart

---

## 📸 Screenshots

Add screenshots of your application here.

Example:

```
screenshots/
├── home.png
├── recruiter_mode.png
├── candidate_mode.png
└── result.png
```

---

## 🔮 Future Enhancements

* Resume Ranking
* Bulk Resume Screening
* Multi-Resume Comparison
* Resume Export Report (PDF)
* Database Integration
* Authentication System
* LLM-based Resume Feedback
* Cloud Deployment

---

## 👨‍💻 Author

**Mohammed Asma**

GitHub: https://github.com/mohammedasma731

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub. It helps others discover the project and supports future improvements.

---

## 📄 License

This project is developed for educational and learning purposes.
