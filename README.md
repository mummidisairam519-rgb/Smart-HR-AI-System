# 🚀 AI-Driven Smart Employee Management & Recruitment System

## 📌 Project Overview

This project is a full-stack HR intelligence platform designed to streamline recruitment processes, improve employee engagement, and enhance retention management using AI-driven and data-centric approaches.

Built using Python, PostgreSQL, Streamlit, and Scikit-learn.

---

## 🎯 Key Features

### 🔐 Role-Based Access Control
- HR → Full system access
- Manager → Department-level access
- Employee → Self-dashboard access

### 🤖 AI Resume Shortlisting
- TF-IDF Vectorization
- Cosine Similarity Scoring
- Automated candidate ranking

### 📊 HR Analytics Dashboard
- Employee performance tracking
- Attrition risk visualization
- Retention rate estimation
- Recruitment efficiency metrics

### 📋 Recruitment Workflow
Application → AI Screening → Shortlist → Interview → Evaluation → Offer

---

## 🗄 Database Structure

### Employees Table
- employee_id
- name
- department
- skills
- attendance_percent
- performance_score
- engagement_score
- training_hours
- salary_growth_percent
- attrition_risk_score

### Candidates Table
- candidate_id
- resume_text
- extracted_skills
- skill_match_score
- interview_status
- evaluation_score
- final_decision
- time_to_hire_days

### Users Table
- user_id
- name
- role
- department
- password_hash

---

## 🏗 System Architecture

User → Streamlit UI → Python Backend → AI Engine → PostgreSQL → Dashboard

---

## 🛠 Tech Stack

- Python
- Streamlit
- PostgreSQL
- SQLAlchemy
- Scikit-learn
- Pandas
- NumPy

---

## ▶️ How to Run Locally

1. Clone the repository:


2. Create virtual environment:



3. Install dependencies:



4. Setup PostgreSQL database:



5. Run the application:



---

## 📈 Business Impact

✔ Reduces manual resume screening time  
✔ Improves hiring efficiency  
✔ Enables data-driven HR decisions  
✔ Supports predictive retention analysis  

---

## 🔮 Future Enhancements

- Advanced ML-based attrition prediction
- Payroll integration
- Automated interview scheduling
- Cloud deployment (AWS/Azure)

---

## 👨‍💻 Author

Developed by Mummidi Sai Ram  
SkillHigh HR Challenge Submission


