# 🎯 Day 3: Logic-Based Resume Analyzer

Welcome to **Day 3** of the 50-Day Python Challenge! Today, we built a functional Resume Scorer using core Python fundamentals.

## 🚀 Overview
This project simulates an **Applicant Tracking System (ATS)**. Instead of using complex AI (which we will add on Day 4!), this version uses **Rule-Based Logic** to evaluate a candidate's resume based on length, contact information, and specific skill keywords.

## ✨ Features
- **Keyword Matching:** Automatically detects technical and soft skills from a predefined database.
- **Dynamic Scoring:** Calculates a score out of 100 based on three weighted criteria.
- **Real-time Feedback:** Provides actionable suggestions (e.g., "Add an email address") to improve the score.
- **Web Interface:** Built with Streamlit for a professional look and feel.

## 🛠️ Concepts Used
- **String Manipulation:** Using `.lower()` and `.split()` to clean and analyze text.
- **Lists & Loops:** Iterating through databases to find matches.
- **Conditional Logic:** Using `if-else` statements to assign scores and generate feedback.
- **UI Design:** Implementing metrics, columns, and status messages in Streamlit.

## 📥 Installation(Terminal)
1. Install Streamlit:
   
   pip install streamlit

2. Run the application:
   
   python -m streamlit run .\Resume_Anayser.py