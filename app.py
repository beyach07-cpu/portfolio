import streamlit as st

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Your Name | Portfolio",
    page_icon="💼",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- CUSTOM CSS STYLING ---
st.markdown("""
<style>
    /* Main container spacing */
    .block-container {
        padding-top: 2.5rem;
        padding-bottom: 3rem;
        max-width: 1050px;
    }
    /* Hero Banner */
    .hero-box {
        background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
        padding: 2.5rem;
        border-radius: 14px;
        color: #F8FAFC;
        margin-bottom: 2rem;
        border: 1px solid #334155;
    }
    .hero-title {
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.3rem;
        color: #FFFFFF;
    }
    .hero-subtitle {
        font-size: 1.15rem;
        color: #94A3B8;
        margin-bottom: 1rem;
    }
    /* Skill Pills */
    .skill-badge {
        display: inline-block;
        background-color: #1E293B;
        color: #E2E8F0;
        padding: 0.35rem 0.85rem;
        border-radius: 999px;
        font-size: 0.85rem;
        margin: 0.25rem 0.2rem;
        border: 1px solid #475569;
    }
    /* Project Cards */
    .project-card {
        background-color: #1E293B;
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid #334155;
        height: 100%;
        margin-bottom: 1rem;
    }
    .project-title {
        font-size: 1.2rem;
        font-weight: 600;
        color: #F8FAFC;
        margin-bottom: 0.5rem;
    }
    .project-desc {
        font-size: 0.95rem;
        color: #CBD5E1;
        margin-bottom: 1rem;
        line-height: 1.5;
    }
    .tech-tag {
        font-size: 0.78rem;
        color: #38BDF8;
        background-color: rgba(56, 189, 248, 0.12);
        padding: 0.2rem 0.6rem;
        border-radius: 6px;
        margin-right: 0.3rem;
    }
</style>
""", unsafe_allow_html=True)

# --- HERO SECTION ---
st.markdown("""
<div class="hero-box">
    <div class="hero-title">Your Name</div>
    <div class="hero-subtitle">Quality Assurance Analyst • Data & Web App Builder • Computer Science Graduate</div>
    <p style="color: #CBD5E1; max-width: 750px; line-height: 1.6;">
        Detail-oriented problem solver focused on software quality assurance, user-centered workflows, 
        and building clean, reliable web applications. Passionate about bridging technical systems 
        with seamless end-user experiences.
    </p>
</div>
""", unsafe_allow_html=True)

# Quick Action Links
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.link_button("🔗 GitHub Profile", "https://github.com/yourusername", use_container_width=True)
with col2:
    st.link_button("💼 LinkedIn", "https://linkedin.com/in/yourusername", use_container_width=True)
with col3:
    st.link_button("✉️ Email Me", "mailto:your.email@example.com", use_container_width=True)
with col4:
    # Replace with st.download_button if you upload a resume.pdf to your repo
    st.link_button("📄 View Resume", "https://github.com/yourusername", use_container_width=True)

st.divider()

# --- NAVIGATION TABS ---
tab_projects, tab_skills, tab_experience, tab_contact = st.tabs([
    "🚀 Featured Projects", 
    "🛠️ Skills & Tools", 
    "🎓 Experience & Education", 
    "📬 Contact"
])

# --- TAB 1: PROJECTS ---
with tab_projects:
    st.subheader("Featured Work")
    
    projects = [
        {
            "title": "Career Diagnostic & CV Matcher",
            "desc": "An interactive career readiness tool that evaluates resumes against job descriptions and generates tailored cover letters.",
            "tags": ["Python", "Streamlit", "UX Design"],
            "repo": "https://github.com/yourusername/project-1",
            "demo": "https://streamlit.io"
        },
        {
            "title": "Financial & Loan Comparison Portal",
            "desc": "Multi-page financial calculator comparing repayment schedules, total costs, and eligibility across different banking models.",
            "tags": ["Python", "Data Analysis", "Streamlit"],
            "repo": "https://github.com/yourusername/project-2",
            "demo": "https://streamlit.io"
        },
        {
            "title": "Enterprise Management & Result System",
            "desc": "Structured desktop and web portal designed for record tracking, role-based access, and automated reporting workflows.",
            "tags": ["C#", ".NET", "SQLite", "QA Testing"],
            "repo": "https://github.com/yourusername/project-3",
            "demo": "https://github.com/yourusername"
        },
        {
            "title": "E-Commerce Analytics & Brand Showcase",
            "desc": "End-to-end digital storefront workflow incorporating visual merchandising, customer feedback tracking, and order fulfillment.",
            "tags": ["Digital Strategy", "Canva", "Analytics"],
            "repo": "https://github.com/yourusername",
            "demo": "https://github.com/yourusername"
        }
    ]

    for i in range(0, len(projects), 2):
        cols = st.columns(2)
        for j in range(2):
            if i + j < len(projects):
                p = projects[i + j]
                with cols[j]:
                    tags_html = "".join([f'<span class="tech-tag">{t}</span>' for t in p["tags"]])
                    st.markdown(f"""
                    <div class="project-card">
                        <div class="project-title">{p['title']}</div>
                        <div class="project-desc">{p['desc']}</div>
                        <div>{tags_html}</div>
                    </div>
                    """, unsafe_allow_html=True)
                    b1, b2 = st.columns(2)
                    with b1:
                        st.link_button("Source Code", p["repo"], use_container_width=True)
                    with b2:
                        st.link_button("Live App", p["demo"], use_container_width=True)
                    st.write("")

# --- TAB 2: SKILLS ---
with tab_skills:
    st.subheader("Core Competencies")
    
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("**Quality Assurance & Testing**")
        qa_skills = ["Manual Testing", "Test Case Design", "Bug Tracking & Reporting", "UAT (User Acceptance Testing)", "Functional & Regression Testing", "Requirement Analysis"]
        st.markdown("".join([f'<span class="skill-badge">{s}</span>' for s in qa_skills]), unsafe_allow_html=True)
        
        st.write("")
        st.markdown("**Tools & Platforms**")
        tools = ["Git & GitHub", "Streamlit Cloud", "VS Code", "Visual Studio", "Canva", "MS Excel / Google Sheets"]
        st.markdown("".join([f'<span class="skill-badge">{s}</span>' for s in tools]), unsafe_allow_html=True)

    with c2:
        st.markdown("**Technical & Web Foundations**")
        tech_skills = ["Python", "Streamlit", "SQL / SQLite", "C# / .NET", "HTML & CSS", "UI/UX Wireframing"]
        st.markdown("".join([f'<span class="skill-badge">{s}</span>' for s in tech_skills]), unsafe_allow_html=True)

        st.write("")
        st.markdown("**Professional Strengths**")
        soft_skills = ["Process Documentation", "Cross-Functional Communication", "Attention to Detail", "Workflow Optimization"]
        st.markdown("".join([f'<span class="skill-badge">{s}</span>' for s in soft_skills]), unsafe_allow_html=True)

# --- TAB 3: EXPERIENCE & EDUCATION ---
with tab_experience:
    st.subheader("Education & Background")
    
    st.markdown("""
    **Bachelor of Science in Computer Science (BSCS)**  
    *2023 – Present*  
    * Relevant Coursework: Software Engineering, Database Systems, Computer Networks, Human-Computer Interaction.
    * Built and tested multiple full-lifecycle academic and web applications with emphasis on clean UI/UX and functional reliability.
    
    ---
    
    **Independent Digital Storefront & Operations Manager**  
    *2024 – Present*  
    * Managed customer communications, order verification, international logistics tracking, and digital content creation.
    * Maintained high customer satisfaction through structured quality checks and clear documentation.
    """)

# --- TAB 4: CONTACT ---
with tab_contact:
    st.subheader("Get In Touch")
    st.write("Have a role, project, or question? Send a message directly below.")
    
    with st.form("contact_form", clear_on_submit=True):
        name = st.text_input("Your Name")
        email = st.text_input("Your Email")
        message = st.text_area("Message")
        submitted = st.form_submit_button("Send Message")
        
        if submitted:
            if name and email and message:
                st.success(f"Thanks {name}! Your message has been recorded. You can also reach me directly at your.email@example.com.")
            else:
                st.warning("Please fill out all fields before submitting.")