import streamlit as st
import pdfplumber
import re


# ---------------- Page Configuration ----------------
st.set_page_config(page_title="Resume Extractor", layout="centered")


# ---------------- Functions ----------------
def extract_text_from_pdf(pdf_file):
    text = ""
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text


def extract_email(text):
    match = re.search(r'[\w\.-]+@[\w\.-]+', text)
    return match.group() if match else "Not found"


def extract_phone(text):
    match = re.search(r'\b\d{10}\b', text)
    return match.group() if match else "Not found"


def extract_skills(text):
    skills_list = [
        "python", "sql", "excel", "machine learning",
        "data analysis", "power bi", "tableau",
        "streamlit", "pandas", "numpy"
    ]
    found_skills = []
    text_lower = text.lower()
    for skill in skills_list:
        if skill in text_lower:
            found_skills.append(skill.title())
    return found_skills if found_skills else ["No skills found"]


# ---------------- Main Function ----------------
def main():
    st.title("📄 Resume Extractor")
    st.write("Upload a resume PDF to extract details")

    uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

    if uploaded_file:
        resume_text = extract_text_from_pdf(uploaded_file)

        st.subheader("📌 Extracted Details")
        st.write("**📧 Email:**", extract_email(resume_text))
        st.write("**📞 Phone:**", extract_phone(resume_text))
        st.write("**🛠 Skills:**", ", ".join(extract_skills(resume_text)))

        with st.expander("Full Resume Text"):
            st.text(resume_text)


# ---------------- Run App ----------------
if __name__ == "__main__":
    main()
