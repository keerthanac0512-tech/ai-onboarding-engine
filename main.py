# main.py
import sys
import os
import tempfile
import pandas as pd
import streamlit as st

# -------------------------------
# Add project root to Python path
# -------------------------------
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# -------------------------------
# Imports
# -------------------------------
from parsing.parser import parse_resume
from skill.skill import skill_gap_analysis
from ui.ui import login_user
from viz_pkg.viz import plot_skill_distribution
from viz_pkg.summary import generate_summary

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="AI Onboarding System", layout="wide")

# -------------------------------
# CUSTOM CSS (Background + Buttons + Inputs + Cards)
# -------------------------------
st.markdown("""
<style>
/* App background */
.stApp {
    background: linear-gradient(to right, #1f4037, #99f2c8);
    color: white;
}

/* Titles and subtitles */
.title {
    text-align: center;
    font-size: 50px;
    font-weight: bold;
}
.subtitle {
    text-align: center;
    font-size: 20px;
}

/* Cards */
.card {
    background-color: rgba(0,0,0,0.6);
    padding: 20px;
    border-radius: 15px;
    margin: 10px 0;
}

/* Buttons */
.stButton>button {
    color: black;
    background-color: #f0f0f0;
    font-weight: bold;
    width: 100%;
}
.stButton>button:hover {
    color: white;
    background-color: #4CAF50;
}

/* Input fields (text, password, textarea) */
div.stTextInput>div>input, div.stTextInput>div>textarea,
div.stTextArea>div>textarea {
    color: black !important;          /* text color */
    background-color: #f0f0f0 !important; /* field background */
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# SESSION STATE
# -------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"

# -------------------------------
# PAGE 1: HOME
# -------------------------------
if st.session_state.page == "home":
    st.markdown("<div class='title'>🚀 AI Onboarding System</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>Smart Resume Analyzer & Career Guide</div>", unsafe_allow_html=True)
    st.markdown("<br><br>", unsafe_allow_html=True)

    if st.button("🔐 Login"):
        st.session_state.page = "login"

# -------------------------------
# PAGE 2: LOGIN
# -------------------------------
elif st.session_state.page == "login":
    st.markdown("<div class='title'>🔐 Login</div>", unsafe_allow_html=True)
    username = st.text_input("User ID")
    password = st.text_input("Password", type="password")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("Login"):
            if login_user(username, password):
                st.session_state.page = "upload"
                st.success("Login Successful ✅")
            else:
                st.error("Invalid Credentials ❌")
    with col2:
        if st.button("⬅ Back"):
            st.session_state.page = "home"

# -------------------------------
# PAGE 3: UPLOAD RESUME & JD
# -------------------------------
elif st.session_state.page == "upload":
    st.title("📄 Upload Resume & Job Description")
    resume = st.file_uploader("Upload Resume", type=["pdf", "docx", "txt"])
    jd = st.file_uploader("Upload Job Description", type=["pdf", "docx", "txt"])

    if st.button("Analyze"):
        if resume:
            with tempfile.NamedTemporaryFile(delete=False) as tmp:
                tmp.write(resume.read())
                resume_path = tmp.name

            parsed = parse_resume(resume_path)

            if parsed:
                st.session_state.parsed = parsed

                # Placeholder: JD skills (can later parse JD)
                jd_skills = ["Python", "Machine Learning", "SQL", "Data Structures"]

                resume_levels = {skill.lower(): "intermediate" for skill in parsed["skills"]}
                result = skill_gap_analysis(resume_levels, jd_skills)
                st.session_state.analysis = result

                # Save CSV for visualization
                df = pd.DataFrame([{
                    "name": parsed["name"],
                    "skills": ",".join(parsed["skills"]),
                    "skill_gaps": ",".join(result["missing_skills"]),
                    "roadmap": ",".join([r["skill"] for r in result["roadmap"]])
                }])
                df.to_csv("output.csv", index=False)
                st.session_state.csv = "output.csv"

                st.session_state.page = "analysis"
            else:
                st.error("❌ Failed to parse the resume. Check file format or content.")
        else:
            st.warning("⚠️ Upload resume first.")

# -------------------------------
# PAGE 4: ANALYSIS
# -------------------------------
elif st.session_state.page == "analysis":
    st.title("📊 Skills & Roadmap")
    result = st.session_state.analysis

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("⚠️ Missing Skills")
    st.write(result["missing_skills"])
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📈 Skills to Improve")
    st.write(result["improvement_skills"])
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🗺️ Roadmap")
    for item in result["roadmap"]:
        st.write(f"• {item['skill']} ({item['duration']})")
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("Next ➡"):
        st.session_state.page = "visualization"

# -------------------------------
# PAGE 5: VISUALIZATION
# -------------------------------
elif st.session_state.page == "visualization":
    st.title("📈 Skill Dashboard")
    fig = plot_skill_distribution(st.session_state.csv)
    if fig:
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("No data to display")

    if st.button("Next ➡"):
        st.session_state.page = "summary"

# -------------------------------
# PAGE 6: SUMMARY
# -------------------------------
elif st.session_state.page == "summary":
    st.title("🧾 Summary")
    summaries = generate_summary(st.session_state.csv)

    for item in summaries:
        st.markdown(f"""
        <div class='card'>
        <h3>👤 {item['name']}</h3>
        <p><b>Skills:</b> {item['skills']}</p>
        <p><b>Skill Gaps:</b> {item['skill_gaps']}</p>
        <p><b>Roadmap:</b> {item['roadmap']}</p>
        </div>
        """, unsafe_allow_html=True)

    if st.button("Next ➡"):
        st.session_state.page = "suggestion"

# -------------------------------
# PAGE 7: SUGGESTIONS
# -------------------------------
elif st.session_state.page == "suggestion":
    st.title("💡 Suggestions")
    st.markdown("""
    <div class='card'>
    ✔ Focus on missing skills first <br>
    ✔ Practice consistently <br>
    ✔ Build real-world projects <br>
    ✔ Keep updating your resume
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h2 style='text-align:center; color:yellow;'>
    🌟 "Success doesn't come from what you do occasionally,
    it comes from what you do consistently." 🌟
    </h2>
    """, unsafe_allow_html=True)

    if st.button("🏠 Go Home"):
        st.session_state.page = "home"
