import streamlit as st
from google import genai
import os
from dotenv import load_dotenv
import PyPDF2
import time

load_dotenv()
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

def extract_text_from_pdf(pdf_file):
    reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

st.set_page_config(page_title="Resume Screener AI", page_icon="🚀", layout="wide")

# --- AZHAGANA DESIGN ---
st.markdown("""
<style>
.main { background: linear-gradient(135deg, #F8F9FF 0%, #FFF5F5 100%); }
.stButton>button { background: linear-gradient(90deg, #FF416C, #FF4B2B); color:white; font-size:20px; font-weight:bold; border-radius:15px; padding:12px; width:100%; border:none; box-shadow: 0 4px 15px rgba(255,65,108,0.4); }
.stButton>button:hover { transform: scale(1.02); }
</style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align:center; background: linear-gradient(90deg, #4A00E0, #FF416C); -webkit-background-clip: text; -webkit-text-fill-color: transparent; font-size:50px;'>🚀 AI-Powered Resume Screener</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; font-size:18px; color:#555;'>Smart Job Matching • Powered by Google Gemini AI</p>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    st.subheader("📋 Job Description")
    job_description = st.text_area("Paste Job Description Here", height=250, placeholder="Example: We are hiring a Python Developer...")
with col2:
    st.subheader("📄 Upload Your Resume")
    uploaded_file = st.file_uploader("Choose your Resume PDF", type=["pdf"])
    if uploaded_file:
        st.success(f"✅ Uploaded: {uploaded_file.name}")

st.markdown("---")

if st.button("✨ Analyse My Resume Now"):
    if uploaded_file is not None and job_description:
        with st.spinner(" analysing... Please wait..."):
            resume_text = extract_text_from_pdf(uploaded_file)
            prompt = f"""
            You are an expert HR Recruiter. Analyse this resume against job description.
            Resume: {resume_text}
            Job Description: {job_description}
            Provide: 1. Match Percentage 2. Strengths 3. Missing Skills 4. Suggestions 5. Final Verdict
            Use simple professional English.
            """
            # Idhu dhan correct model da - 3.8-flash mattum
            try:
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )
                st.success("🎉 Analysis Complete!")
                st.markdown("### 📊 Your Result")
                st.write(response.text)
            except Exception as e:
                if "503" in str(e):
                    st.error("⚠️ Google server busy ah irukku da, 1 min kalichu thirumba try pannu da!")
                else:
                    st.error(f"Error: {e}")
    else:
        st.warning("⚠️ Please upload resume and paste Job Description!")