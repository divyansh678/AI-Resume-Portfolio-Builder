import streamlit as st
from google import genai


# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Resume & Portfolio Builder",
    page_icon="📄",
    layout="wide"
)


# ---------------- GEMINI CLIENT ----------------
client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)


# ---------------- TITLE ----------------
st.title("📄 AI Resume & Portfolio Builder")
st.caption("Create a professional resume, cover letter and portfolio with AI.")

st.divider()


# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.header("⚙️ Options")

    target_role = st.selectbox(
        "Target Job Role",
        [
            "Data Analyst",
            "Data Scientist",
            "AI/ML Engineer",
            "Software Developer",
            "Web Developer",
            "Other"
        ]
    )

    resume_style = st.selectbox(
        "Resume Style",
        [
            "Professional",
            "Modern",
            "Simple"
        ]
    )

    st.divider()

    st.info(
        "Fill in your information and generate your documents."
    )


# ---------------- PERSONAL INFORMATION ----------------
st.header("👤 Personal Information")

col1, col2 = st.columns(2)

with col1:

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")

with col2:

    location = st.text_input("Location")
    linkedin = st.text_input("LinkedIn")
    github = st.text_input("GitHub")


profile_photo = st.file_uploader(
    "Profile Photo (Optional)",
    type=["jpg", "jpeg", "png"]
)


# ---------------- CAREER OBJECTIVE ----------------
st.header("🎯 Career Objective")

objective = st.text_area(
    "Tell us about your career goal",
    placeholder="Example: Aspiring Data Analyst with strong SQL, Python and Power BI skills..."
)


# ---------------- EDUCATION ----------------
st.header("🎓 Education")

col1, col2 = st.columns(2)

with col1:

    degree = st.text_input("Degree")
    university = st.text_input("University / College")

with col2:

    graduation_year = st.text_input("Graduation Year")
    cgpa = st.text_input("CGPA / Percentage")


# ---------------- SKILLS ----------------
st.header("🛠️ Skills")

skills = st.text_area(
    "Skills",
    placeholder="Python, SQL, Power BI, Excel, Machine Learning..."
)


# ---------------- PROJECTS ----------------
st.header("💻 Projects")

project_name = st.text_input("Project Name")

project_description = st.text_area(
    "Project Description",
    placeholder="Describe what you built and what problem it solves..."
)

project_technologies = st.text_input(
    "Technologies Used",
    placeholder="Python, SQL, Power BI..."
)

project_link = st.text_input(
    "Project Link (Optional)"
)


# ---------------- EXPERIENCE ----------------
st.header("💼 Experience")

experience = st.text_area(
    "Experience / Internship",
    placeholder="Company, role, duration and responsibilities..."
)


# ---------------- CERTIFICATIONS ----------------
st.header("🏆 Certifications")

certifications = st.text_area(
    "Certifications",
    placeholder="Microsoft DP-600, Python Certification, Power BI..."
)


# ---------------- ACHIEVEMENTS ----------------
st.header("⭐ Achievements")

achievements = st.text_area(
    "Achievements",
    placeholder="Hackathons, competitions, awards, etc."
)


# ---------------- JOB DESCRIPTION ----------------
st.header("🎯 Target Job")

job_description = st.text_area(
    "Job Description",
    placeholder="Paste the job description here to tailor your resume..."
)


st.divider()


# ---------------- BUTTONS ----------------
col1, col2, col3 = st.columns(3)

with col1:

    generate_resume = st.button(
        "📄 Generate Resume",
        type="primary",
        use_container_width=True
    )

with col2:

    generate_cover = st.button(
        "✉️ Generate Cover Letter",
        use_container_width=True
    )

with col3:

    generate_portfolio = st.button(
        "🌐 Generate Portfolio",
        use_container_width=True
    )


# ============================================================
#                    AI RESUME GENERATION
# ============================================================

if generate_resume:

    prompt = f"""
Create a professional, ATS-friendly resume for the following candidate.

Target Role:
{target_role}

Resume Style:
{resume_style}

Candidate Information:

Name:
{name}

Email:
{email}

Phone:
{phone}

Location:
{location}

LinkedIn:
{linkedin}

GitHub:
{github}

Career Objective:
{objective}

Education:
Degree: {degree}
University: {university}
Graduation Year: {graduation_year}
CGPA/Percentage: {cgpa}

Skills:
{skills}

Project:
Name: {project_name}
Description: {project_description}
Technologies: {project_technologies}
Link: {project_link}

Experience:
{experience}

Certifications:
{certifications}

Achievements:
{achievements}

Target Job Description:
{job_description}


IMPORTANT INSTRUCTIONS:

1. Create a professional resume suitable for a student/fresher.
2. Tailor the resume to the target job role.
3. Use the job description to emphasize relevant skills and projects.
4. Do not invent experience, education, skills, achievements, or certifications.
5. Do not add information that was not provided by the candidate.
6. Use concise and professional language.
7. Use strong action verbs where appropriate.
8. Keep the resume clean and easy to read.
9. Use clear sections such as:
   - Professional Summary
   - Education
   - Skills
   - Projects
   - Experience
   - Certifications
   - Achievements
10. If a section has no information, do not invent content for it.
"""

    with st.spinner("🤖 Generating your resume..."):

        try:

            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt
            )

            resume = response.text

            st.divider()

            st.header("📄 AI Generated Resume")

            st.markdown(resume)

            st.download_button(
                label="⬇️ Download Resume",
                data=resume,
                file_name="AI_Generated_Resume.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(
                f"Something went wrong while generating the resume: {e}"
            )


# ============================================================
#                    COVER LETTER
# ============================================================

if generate_cover:

    prompt = f"""
Write a professional and personalized cover letter for this candidate.

Name: {name}

Target Role: {target_role}

Education:
{degree}, {university}

Skills:
{skills}

Projects:
{project_name}
{project_description}

Experience:
{experience}

Target Job Description:
{job_description}

Instructions:

- Keep it professional and concise.
- Tailor it to the target role.
- Highlight relevant skills and projects.
- Do not invent information.
- Make it suitable for a student/fresher.
"""

    with st.spinner("✉️ Generating cover letter..."):

        try:

            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt
            )

            cover_letter = response.text

            st.divider()

            st.header("✉️ AI Generated Cover Letter")

            st.markdown(cover_letter)

            st.download_button(
                label="⬇️ Download Cover Letter",
                data=cover_letter,
                file_name="AI_Cover_Letter.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(
                f"Something went wrong while generating the cover letter: {e}"
            )


# ============================================================
#                    PORTFOLIO
# ============================================================

if generate_portfolio:

    prompt = f"""
Create professional portfolio website content for the following candidate.

Name:
{name}

Target Role:
{target_role}

Career Objective:
{objective}

Education:
{degree}
{university}

Skills:
{skills}

Project:
{project_name}
{project_description}

Technologies:
{project_technologies}

Experience:
{experience}

Certifications:
{certifications}

Achievements:
{achievements}

Instructions:

- Create concise portfolio content.
- Include:
  1. Hero/Introduction
  2. About Me
  3. Skills
  4. Projects
  5. Experience
  6. Certifications
  7. Achievements
- Keep the tone professional.
- Do not invent information.
"""

    with st.spinner("🌐 Generating portfolio content..."):

        try:

            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=prompt
            )

            portfolio = response.text

            st.divider()

            st.header("🌐 AI Generated Portfolio")

            st.markdown(portfolio)

            st.download_button(
                label="⬇️ Download Portfolio",
                data=portfolio,
                file_name="AI_Portfolio.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(
                f"Something went wrong while generating the portfolio: {e}"
            )