import streamlit as st
import plotly.express as px
from modules.predictor import predict_job_role, predict_top_roles
from modules.matcher import calculate_match
from modules.analyzer import analyze, skill_match_percentage
from modules.recommendation import recommendation
from modules.pdf_parser import extract_text

st.set_page_config(
    page_title="SmartHire ATS",
    page_icon="💼",
    layout="wide"
)

# -------------------- CSS --------------------

st.markdown("""
<style>

.main{
    background-color:#F4F7FC;
}

h1{
    color:#1E3A8A;
    text-align:center;
}

h2,h3{
    color:#2563EB;
}

.stButton>button{
    width:100%;
    background:linear-gradient(90deg,#2563EB,#3B82F6);
    color:white;
    border-radius:10px;
    height:50px;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#1D4ED8;
}

div[data-testid="metric-container"]{
    background:white;
    border-radius:15px;
    padding:20px;
    box-shadow:0px 2px 10px rgba(0,0,0,.15);
}

div.stAlert{
    border-radius:10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------- Sidebar ----------------

st.sidebar.title("💼 SmartHire ATS")

mode = st.sidebar.radio(
    "Select Mode",
    [
        "Recruiter",
        "Candidate"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info("""
### 📌 SmartHire ATS

**Features**

✅ Resume PDF Upload

✅ ATS Match Score

✅ Skill Match Score

✅ Matched Skills

✅ Missing Skills

✅ Skill Recommendations

✅ Top 3 Suitable Roles

✅ Hiring Recommendation
""")

st.title("🤖 AI-Powered Resume Screening System")
st.caption("An Intelligent Applicant Tracking System (ATS) using Machine Learning")

# ======================================================
# Candidate Mode
# ======================================================

if mode == "Candidate":

    st.header("🎯 Find Your Suitable Job Role")

    resume = st.text_area(
        "Paste Resume",
        height=250
    )

    if st.button("Predict Job Role"):

        if resume.strip() == "":

            st.warning("Please enter your resume.")

        else:

            best_role = predict_job_role(resume)

            roles = predict_top_roles(resume)

            st.success(f"🎯 Best Match : **{best_role}**")

            st.subheader("Other Suitable Roles")

            for i, (role, confidence) in enumerate(roles, start=1):

                st.write(f"**{i}. {role}** — {confidence*100:.1f}%")

# ======================================================
# Recruiter Mode
# ======================================================

else:

    st.header("📄 Resume Screening")

    uploaded_resume = st.file_uploader(
        "Upload Resume (PDF)",
        type=["pdf"]
    )

    resume = ""

    if uploaded_resume:

        resume = extract_text(uploaded_resume)

        st.success("✅ Resume Uploaded Successfully")

        with st.expander("📄 View Extracted Resume"):

            st.text(resume[:3000])

    jd = st.text_area(
        "Paste Job Description",
        height=220
    )

    if st.button("Analyze Candidate"):

        if resume == "" or jd.strip() == "":

            st.warning("Please upload a resume and enter a Job Description.")

        else:

            progress = st.progress(0)

            progress.progress(20)

            score = calculate_match(resume, jd)

            progress.progress(50)

            skill_score = skill_match_percentage(resume, jd)

            matched, missing = analyze(resume, jd)

            progress.progress(80)

            decision = recommendation(score)

            roles = predict_top_roles(resume)

            progress.progress(100)
            # =================== DASHBOARD ===================

            col1, col2 = st.columns(2)

            with col1:
                st.metric("📊 ATS Match Score", f"{score}%")

            with col2:
                st.metric("🛠 Skill Match", f"{skill_score}%")

            st.progress(score / 100)

# =================== SUMMARY ===================

            st.subheader("📋 Candidate Summary")

            if score >= 85:
                st.success(
                    "The candidate strongly matches the job requirements and is suitable for further evaluation."
                )

            elif score >= 70:
                st.info(
                    "The candidate satisfies most job requirements but has a few skill gaps."
                )

            else:
                st.warning(
                    "The candidate requires additional skills before being considered."
                )

            # =================== SKILLS ===================

            left, right = st.columns(2)

            with left:

                st.subheader(f"✅ Matched Skills ({len(matched)})")

                if matched:

                    for skill in matched:

                        st.success(f"✔ {skill}")

                else:

                    st.info("No matching skills found.")

            with right:

                st.subheader(f"❌ Missing Skills ({len(missing)})")

                if missing:

                    for skill in missing:

                        st.error(f"✘ {skill}")

                else:

                    st.success("No missing skills!")
                # =================== SKILL DISTRIBUTION ===================

            st.subheader("📊 Skill Distribution")

            fig = px.pie(
                values=[len(matched), len(missing)],
                names=["Matched Skills", "Missing Skills"],
                title="Resume Skill Analysis"
            )

            st.plotly_chart(fig, use_container_width=True)

            # =================== RECOMMENDATIONS ===================

            st.subheader("💡 Skill Recommendations")

            if missing:

                for skill in missing:

                    st.info(f"📘 Learn {skill}")

            else:

                st.success("Candidate already possesses all required skills.")

            # =================== OTHER ROLES ===================

            st.subheader("🎯 Other Suitable Roles")

            for i, (role, confidence) in enumerate(roles, start=1):

                st.write(
                    f"**{i}. {role}** — {confidence*100:.1f}% confidence"
                )

            # =================== HIRING DECISION ===================

            st.subheader("🟢 Hiring Recommendation")

            st.success(decision)

            # =================== FOOTER ===================

            st.markdown("---")

            st.caption(
                "© 2026 SmartHire ATS | Built with Streamlit, Scikit-learn & Python"
            )
