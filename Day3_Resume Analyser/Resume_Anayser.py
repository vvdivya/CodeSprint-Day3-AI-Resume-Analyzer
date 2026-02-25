import streamlit as st

# Setup Page
st.set_page_config(page_title="CodeSprint Resume", page_icon="🎯")

st.title("🎯Resume Analyzer")

# User Input
resume_text = st.text_area("Paste your Resume Text below:", height=300)

if st.button("Analyze Resume"):
    if resume_text:
        # 1. Processing
        words = resume_text.lower().split()
        word_count = len(words)
        
        # 2. Skill Detection (Dictionary)
        skills_db = ['python', 'java', 'javascript', 'html', 'css', 'sql', 'excel', 'communication', 'leadership']
        found_skills = [skill for skill in skills_db if skill in resume_text.lower()]
        
        # 3. Scoring Logic
        score = 0
        suggestions = []
        
        # Word Count Score
        if 200 <= word_count <= 500:
            score += 30
        else:
            suggestions.append("Adjust word count to be between 200-500 words.")
            
        # Contact Info Check
        if "@" in resume_text:
            score += 20
        else:
            suggestions.append("Add an email address.")
            
        # Skills Score
        skill_score = len(found_skills) * 10
        score += min(skill_score, 50) # Cap at 50
        
        # 4. Display Results
        st.divider()
        st.metric("Resume Score", f"{score}/100")
        
        col1, col2 = st.columns(2)
        with col1:
            st.write(f"**Word Count:** {word_count}")
            st.write(f"**Skills Detected:** {', '.join(found_skills) if found_skills else 'None'}")
            
        with col2:
            st.write("**Suggestions:**")
            for note in suggestions:
                st.write(f"- {note}")
                
        if score > 70:
            st.success("Strong Resume!")
        else:
            st.warning("Needs Improvement.")
    else:
        st.error("Please paste some text first!")