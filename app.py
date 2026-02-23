from resume_ai import match_resume_to_job
import streamlit as st
import pandas as pd
from resume_ai import match_resume_to_job
from database import engine

st.set_page_config(page_title="Smart HR AI System", layout="wide")

st.title("🚀 AI Smart Employee Management & Recruitment System")

menu = ["Dashboard", "Resume Screening", "Attrition Prediction"]
choice = st.sidebar.selectbox("Navigation", menu)

# ------------------ DASHBOARD ------------------

if choice == "Dashboard":
    st.header("📊 HR Analytics Dashboard")

    query = "SELECT * FROM employees;"
    df = pd.read_sql(query, engine)

    st.subheader("Employee Data")
    st.dataframe(df)

    st.subheader("Performance Chart")
    st.bar_chart(df["performance_score"])

    st.subheader("Attrition Risk Chart")
    st.line_chart(df["attrition_risk_score"])

# ------------------ RESUME SCREENING ------------------

elif choice == "Resume Screening":
    st.header("🤖 AI Resume Matching")

    resume = st.text_area("Paste Resume Text")
    job = st.text_area("Paste Job Description")

    if st.button("Match Candidate"):
        if resume and job:
            score = match_resume_to_job(resume, job)
            st.success(f"Match Score: {score}%")
        else:
            st.warning("Please enter both resume and job description.")

# ------------------ ATTRITION ------------------

elif choice == "Attrition Prediction":
    st.header("📉 Attrition Risk Predictor")
    st.info("Model integration coming next step.")
