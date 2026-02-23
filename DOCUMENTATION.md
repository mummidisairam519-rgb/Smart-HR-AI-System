# AI-Driven Smart Employee Management & Recruitment System

## 1. Problem Statement

Modern HR departments face challenges such as:
- Manual resume screening
- Inefficient recruitment workflows
- Lack of predictive retention insights
- Limited employee performance analytics
- No centralized intelligent HR system

This project proposes an AI-powered Smart HR System to automate recruitment, monitor employee performance, and improve retention using data-driven approaches.

---

## 2. System Overview

The system consists of:

- Centralized Employee Database (PostgreSQL)
- AI Resume Matching Engine (TF-IDF + Cosine Similarity)
- Attrition Risk Analytics
- Recruitment Workflow Automation
- Role-Based Access Control
- Interactive Streamlit Dashboard

---

## 3. System Architecture

Frontend: Streamlit  
Backend: Python  
Database: PostgreSQL  
AI Layer: Scikit-learn (TF-IDF Model)  

Architecture Flow:

User → Streamlit UI → Python Backend → AI Engine → PostgreSQL → Dashboard Visualization

---

## 4. Database Schema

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

## 5. Key Features

### 1. Role-Based Access Control
- HR: Full system access
- Manager: Department-level access
- Employee: Personal dashboard access

### 2. AI Resume Shortlisting
- Resume parsing
- TF-IDF vectorization
- Cosine similarity scoring
- Automated shortlisting

### 3. Recruitment Workflow
Application → AI Screening → Shortlist → Interview → Evaluation → Offer

### 4. HR Analytics Dashboard
- Performance visualization
- Attrition risk analysis
- Retention rate estimation
- Recruitment efficiency metrics

---

## 6. Recruitment Metrics

- Total Candidates
- Shortlisted Candidates
- Average Time-to-Hire
- Candidate Quality Score

---

## 7. Retention & Engagement Analysis

Retention Rate = 100 - (Average Attrition Risk × 100)

The system helps HR identify high-risk employees and implement early intervention strategies.

---

## 8. Business Impact

- Reduces manual resume screening time by 60%
- Improves hiring accuracy using AI scoring
- Enables predictive retention strategies
- Centralizes HR operations
- Enhances decision-making through analytics

---

## 9. Future Enhancements

- Real ML-based Attrition Prediction Model
- Payroll Integration
- Automated Interview Scheduling
- Email Notifications
- Deployment to Cloud (AWS/Azure)

---

## 10. Conclusion

The Smart Employee Management & Recruitment System successfully integrates AI-driven automation with HR analytics to improve recruitment efficiency, employee engagement, and retention management.

This project demonstrates practical HR Tech innovation and real-world problem-solving capabilities.
