import streamlit as st
from utils import extract_text
from resume_parser import clean_text, extract_keywords, compute_similarity

st.set_page_config(page_title="Resume Matcher", layout="centered")
st.title("📄 Resume Parser & Job Matcher")

resume_file = st.file_uploader("Upload Resume (PDF/DOCX)", type=["pdf", "docx"])
jd_file = st.file_uploader("Upload Job Description (PDF/DOCX/TXT)", type=["pdf", "docx", "txt"])

if resume_file and jd_file:
    try:
        resume_text = extract_text(resume_file)
        jd_text = extract_text(jd_file)

        # Display preview
        st.subheader("📋 Resume Preview")
        st.text(resume_text[:500] or "❌ Could not extract text from resume.")

        st.subheader("📋 JD Preview")
        st.text(jd_text[:500] or "❌ Could not extract text from job description.")

        if not resume_text.strip() or not jd_text.strip():
            st.error("❌ One of the uploaded files could not be read or was empty.")
        else:
            clean_resume = clean_text(resume_text)
            clean_jd = clean_text(jd_text)

            similarity = compute_similarity(clean_resume, clean_jd)

            resume_keywords = extract_keywords(clean_resume)
            jd_keywords = extract_keywords(clean_jd)

            matched_keywords = set(resume_keywords) & set(jd_keywords)

            st.subheader(f"🧠 Similarity Score: {similarity}%")
            st.markdown("### ✅ Matched Keywords")
            st.write(", ".join(matched_keywords) or "No keyword matches found.")
    except Exception as e:
        st.error(f"Something went wrong: {e}")
else:
    st.info("📂 Please upload both a resume and a job description file.")
