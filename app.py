
import streamlit as st

st.set_page_config(page_title="Smart AI Career Navigator", page_icon="🚀", layout="wide")

st.markdown("""
<style>
.main-title{
text-align:center;
font-size:42px;
font-weight:bold;
color:#00D4FF;
}
.card{
padding:15px;
border-radius:12px;
background:#1f2937;
margin-bottom:10px;
border-left:5px solid #00D4FF;
}
.small{
font-size:15px;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">🚀 Smart AI Career Navigator</div>', unsafe_allow_html=True)
st.write("Personalized Career Guidance, Skill Gap Analysis, Roadmaps & Internship Recommendations")

with st.sidebar:
    st.header("🎯 Career Advisor")
    st.info("""
    Features
    • Career Guidance
    • Skill Gap Analysis
    • Internship Suggestions
    • Learning Roadmaps
    • Certifications
    • Projects
    • Download Report
    """)

skills_text = st.text_area(
    "🛠 Enter your skills (comma separated)",
    placeholder="Python, SQL, Machine Learning"
)

domain = st.selectbox(
    "🎓 Select Domain",
    [
        "AI & Machine Learning",
        "Data Analytics",
        "Python Development",
        "Web Development",
        "IoT & Embedded Systems"
    ]
)

st.file_uploader("📄 Upload Resume (Optional)", type=["pdf", "txt"])

if st.button("🔍 Generate Career Report"):
    skills = [s.strip().lower() for s in skills_text.split(",") if s.strip()]

    domain_data = {
        "AI & Machine Learning": {
            "required":["python","machine learning","sql","statistics"],
            "careers":["AI Engineer","ML Engineer","Data Scientist"],
            "internships":["AI Intern","ML Intern","Data Science Intern","Generative AI Intern"],
            "projects":["AI Chatbot","Resume Analyzer","Sign Language Translator","Emotion Music Recommender"],
            "certs":["Microsoft AI Fundamentals","Google AI Essentials","Machine Learning Specialization"],
            "roadmap":[
                "Python","Data Structures","Statistics","Machine Learning",
                "Deep Learning","NLP / Computer Vision","Projects","Internship","AI Engineer"
            ],
            "salary":"₹6–20 LPA"
        },
        "Data Analytics":{
            "required":["excel","sql","python","power bi"],
            "careers":["Data Analyst","Business Analyst","BI Analyst"],
            "internships":["Data Analyst Intern","MIS Intern","Business Analyst Intern"],
            "projects":["Sales Dashboard","Student Analytics Dashboard","HR Analytics"],
            "certs":["Google Data Analytics","Power BI Certification"],
            "roadmap":[
                "Excel","SQL","Python","Pandas","Power BI/Tableau",
                "Dashboards","Projects","Internship","Data Analyst"
            ],
            "salary":"₹4–12 LPA"
        },
        "Python Development":{
            "required":["python","oop","sql"],
            "careers":["Python Developer","Backend Developer"],
            "internships":["Python Developer Intern","Backend Intern"],
            "projects":["Library Management System","Inventory System","Task Manager"],
            "certs":["Python for Everybody","Python Essentials"],
            "roadmap":[
                "Python","OOP","File Handling","SQL","APIs",
                "Flask/Django","Projects","Internship","Python Developer"
            ],
            "salary":"₹4–10 LPA"
        },
        "Web Development":{
            "required":["html","css","javascript"],
            "careers":["Frontend Developer","Full Stack Developer"],
            "internships":["Frontend Intern","Web Developer Intern","Full Stack Intern"],
            "projects":["Portfolio Website","NGO Website","E-Commerce Website"],
            "certs":["Meta Front-End Developer","Responsive Web Design"],
            "roadmap":[
                "HTML","CSS","JavaScript","React",
                "Backend","Database","Projects","Internship","Full Stack Developer"
            ],
            "salary":"₹4–15 LPA"
        },
        "IoT & Embedded Systems":{
            "required":["c","arduino","iot"],
            "careers":["IoT Engineer","Embedded Engineer"],
            "internships":["IoT Intern","Embedded Systems Intern"],
            "projects":["Smart Factory Monitoring","Smart Home Automation","Smart Agriculture"],
            "certs":["IoT Fundamentals","Embedded Systems Certification"],
            "roadmap":[
                "C Programming","Microcontrollers","Arduino","Sensors",
                "IoT Platforms","Cloud Integration","Projects","Internship","IoT Engineer"
            ],
            "salary":"₹4–12 LPA"
        }
    }

    data = domain_data[domain]

    matched = sum(1 for r in data["required"] if r in skills)
    score = int((matched / len(data["required"])) * 100)

    missing = [r for r in data["required"] if r not in skills]

    st.subheader("📊 Career Readiness Score")
    st.progress(score)
    st.success(f"Readiness Score: {score}%")

    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Skills Matched", matched)
    c2.metric("Internships", len(data["internships"]))
    c3.metric("Projects", len(data["projects"]))
    c4.metric("Careers", len(data["careers"]))

    st.subheader("🧠 Personalized Career Guidance")

    if score >= 75:
        st.success(
            f"You already have a strong foundation for {domain}. Focus on advanced projects, GitHub portfolio building and internship applications."
        )
    elif score >= 40:
        st.warning(
            f"You are on the right path for {domain}, but should strengthen missing skills before applying widely."
        )
    else:
        st.error(
            f"Build the core skills first, complete certifications, and create 2–3 projects before targeting internships."
        )

    st.subheader("🎯 Skill Gap Analysis")
    if missing:
        for m in missing:
            st.write("❌", m)
    else:
        st.success("No major skill gaps detected.")

    tab1,tab2,tab3,tab4,tab5 = st.tabs(
        ["💼 Careers","🏢 Internships","🚀 Projects","📜 Certifications","🛣 Roadmap"]
    )

    with tab1:
        for item in data["careers"]:
            st.markdown(f"<div class='card'>{item}</div>", unsafe_allow_html=True)
        st.info(f"Expected Salary Range: {data['salary']}")

    with tab2:
        for item in data["internships"]:
            st.markdown(f"<div class='card'>{item}</div>", unsafe_allow_html=True)

        st.subheader("Suggested Platforms")
        st.write("• Internshala")
        st.write("• LinkedIn Jobs")
        st.write("• Wellfound")
        st.write("• Naukri")

    with tab3:
        for item in data["projects"]:
            st.markdown(f"<div class='card'>{item}</div>", unsafe_allow_html=True)

    with tab4:
      for item in data["certs"]:
        st.markdown(
            f"<div class='card'>🏆 {item}</div>",
            unsafe_allow_html=True
        )
    with tab5:
        roadmap = " → ".join(data["roadmap"])
        st.success(roadmap)

    report = f"""
SMART AI CAREER REPORT

Domain: {domain}
Readiness Score: {score}%

Recommended Careers:
{chr(10).join(data["careers"])}

Recommended Internships:
{chr(10).join(data["internships"])}

Projects:
{chr(10).join(data["projects"])}

Certifications:
{chr(10).join(data["certs"])}

Missing Skills:
{chr(10).join(missing)}
"""

    st.download_button(
        "📥 Download Career Report",
        report,
        file_name="career_report.txt"
    )
