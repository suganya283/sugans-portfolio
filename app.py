import streamlit as st
import os 
# ===== PAGE CONFIG =====
st.set_page_config(page_title="Suganya Munuswamy | Portfolio", page_icon="👑", layout="wide")

# ===== MINT GREEN + VERTICAL ALIGNMENT =====
# st.markdown("""
# <style>
# .stApp { background-color: #E8F5E9; }

# /* Full page vertical stack - center */
# .main .block-container {
#     display: flex;
#     flex-direction: column;
#     align-items: stretch;
#     gap: 10px;
#     max-width: 750px;
#     margin: 0 auto;
#     padding-top: 30px;
# }

# /* Card - Vertical Alignment */
# .card {
#     background-color: white;
#     padding: 22px 25px;
#     border-radius: 15px;
#     box-shadow: 0 4px 8px rgba(0,0,0,0.08);
#     margin-bottom: 8px;
#     border-left: 5px solid #66BB6A;
#     display: flex;
#     flex-direction: column;
#     justify-content: center;
#     align-items: flex-start;
#     text-align: left;
#     width: 100%;
# }

# .card h3 {
#     margin: 0 0 8px 0;
#     vertical-align: middle;
# }

# .card p {
#     margin: 4px 0;
#     line-height: 1.6;
#     vertical-align: middle;
# }

# h1, h2, h3 { color: #1B5E20 !important; text-align: left; }

# .stButton>button {
#     background-color: #2E7D32;
#     color: white;
#     border-radius: 20px;
#     display: flex;
#     align-items: center;
#     justify-content: center;
#     width: 100%;
# }

# input, textarea {
#     vertical-align: middle;
# }
# </style>
# """, unsafe_allow_html=True)
st.markdown("""
<style>
.stApp { background-color: #E8F5E9; }

.main .block-container {
    display: flex;
    flex-direction: column;
    align-items: stretch;
    gap: 10px;
    max-width: 750px;
    margin: 0 auto;
    padding-top: 30px;
}

/* ===== ANIMATIONS ===== */
@keyframes fadeInUp {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes glow {
    0% { text-shadow: 0 0 5px #66BB6A; }
    50% { text-shadow: 0 0 20px #2E7D32; }
    100% { text-shadow: 0 0 5px #66BB6A; }
}

@keyframes popIn {
    from { opacity: 0; transform: scale(0.9); }
    to { opacity: 1; transform: scale(1); }
}

.card {
    background-color: white;
    padding: 22px 25px;
    border-radius: 15px;
    box-shadow: 0 4px 8px rgba(0,0,0,0.08);
    margin-bottom: 8px;
    border-left: 5px solid #66BB6A;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: flex-start;
    width: 100%;
    animation: fadeInUp 0.8s ease-out;
    transition: all 0.3s ease;
}

/* Hover - Card perusa aagum */
.card:hover {
    transform: translateY(-5px) scale(1.02);
    box-shadow: 0 12px 25px rgba(46,125,50,0.25);
    border-left: 5px solid #1B5E20;
    cursor: pointer;
}

.card h3 { margin: 0 0 8px 0; }
.card p { margin: 4px 0; line-height: 1.6; }

h1 {
    color: #1B5E20 !important;
    animation: glow 2s infinite, popIn 0.8s ease-out;
}

h2, h3 { color: #1B5E20 !important; }

.stButton>button {
    background-color: #2E7D32;
    color: white;
    border-radius: 20px;
    width: 100%;
    transition: all 0.3s ease;
}
.stButton>button:hover {
    background-color: #1B5E20;
    transform: scale(1.05);
}
</style>
""", unsafe_allow_html=True)

# ===== HEADER - VERTICAL CENTER =====
# ===== HEADER - WITH LINKEDIN + GITHUB =====
st.markdown("""
<div style="display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; gap:10px;">
<h1 style="text-align:center; margin:0;">👑 Suganya Sudarsan</h1>
<p style="font-size:18px; margin:0;"><b>Data Analysis | Project Coordinator | Android Developer | 13+ Years in IT @ NASO Technologies</b></p>
<p style="margin:0;">📍 Chennai, Tamil Nadu</p>
</div>
""", unsafe_allow_html=True)

# Buttons - 4 in a row - Same Style
b1, b2, b3, b4 = st.columns(4)

with b1:
    st.link_button("🔗 LinkedIn", "https://www.linkedin.com/in/suganya-munuswamy-798a4463", use_container_width=True)
with b2:
    st.link_button("🐙 GitHub", "https://github.com/suganya283/", use_container_width=True)
with b3:
    st.link_button("📩 Email Me", "mailto:sugan.lakshna@gmail.com", use_container_width=True)
with b4:
    # Resume Download
    resume_path = "Suganya_Munuswamy_Resume.pdf"
    if os.path.exists(resume_path):
        with open(resume_path, "rb") as f:
            st.download_button(
                label="📄 Resume",
                data=f,
                file_name="Suganya_Munuswamy_Resume.pdf",
                mime="application/pdf",
                use_container_width=True
            )
    else:
        st.link_button("📄 Resume", "https://www.linkedin.com/in/suganya-munuswamy-798a4463", use_container_width=True)

st.write("---")

# ===== ABOUT =====
st.subheader("👩‍💻 About Me")
st.markdown("""
<div class="card">
<p>13+ Years experienced <b>Project Coordinator at NASO Technologies</b> - now focusing on <b>Data Analytics & Project Management</b>.</p>
<p>From <b>Android Development → Project Coordination → Data Analytics</b> - I bring Tech + Team + Data together.</p>
<p>Currently building <b>Python / SQL / Power BI Dashboards</b> and managing end-to-end project delivery with Agile.</p>
<p>🎯 <b>Goal:</b> Data Analyst / Project Manager role where I can turn data into decisions.</p>
</div>
""", unsafe_allow_html=True)

# ===== SKILLS =====
st.subheader("🛠️ Skills - Currently Focusing On")

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("""
    <div class="card" style="min-height:180px; align-items:center; text-align:center;">
    <h3>📊 Data Analytics</h3>
    <p>Python, Pandas, NumPy</p>
    <p>SQL, Excel</p>
    <p>Power BI, Tableau</p>
    <p>Streamlit Dashboards</p>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="card" style="min-height:180px; align-items:center; text-align:center;">
    <h3>📋 Project Management</h3>
    <p>Agile / Scrum</p>
    <p>Jira, Trello, Asana</p>
    <p>Team Coordination</p>
    <p>Risk & Delivery Management</p>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="card" style="min-height:180px; align-items:center; text-align:center;">
    <h3>📱 Tech Background</h3>
    <p>Android Native, React Native</p>
    <p>API Integration</p>
    <p>GitHub, Mentoring 50+ Interns</p>
    <p>LLM</p>
    </div>
    """, unsafe_allow_html=True)

# ===== EXPERIENCE =====
st.subheader("💼 Experience")
st.markdown("""
<div class="card">
<h3>Project Coordinator - NASO Technologies</h3>
<p><b>2013 - Present | 13+ Years | Chennai</b></p>
<p>• Started as Associate Software Engineer → Grown to Project Coordinator</p>
<p>• Coordinated 10+ projects, Mentored 50+ Interns / Mentors</p>
<p>• Lead the Development for KAVIGAI(React & Android Native) & Baisquare</p>
<p>• Awarded Best Android Developer for mPathy</p>
</div>
""", unsafe_allow_html=True)

# ===== PROJECTS =====
# ===== PROJECTS - 3 IN A ROW =====
st.subheader("📱 NASO/OWN Projects - 8 Projects")

# --- ROW 1 ---
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
        <div class="card" style="min-height:260px;">
        <h3>1. Sales Dashboard</h3>
        <p><b>Python / Streamlit</b></p>
        <p>Filters, Charts</p>
        <p>KPIs, Export</p>
         <div style="display:flex; gap:8px; margin-top:12px;">
        <a href="https://sugan-store-dashboard-5fdeu2vr7qjewreyewuvhy.streamlit.app/" target="_blank" style="{btn_style_live}">🚀 Live Demo</a>
        <a href="https://github.com/suganya283/sugan-store-dashboard" target="_blank" style="{btn_style_git}">🐙 GitHub</a>
        </div>
        </div>
        """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="card" style="min-height:260px;">
    <h3>2. KAVIGAI 👑</h3>
    <p><b>Android + React Native</b></p>
    <p><b>Team Lead</b></p>
    <p>Overall Frontend & API Integration</p>
    </div>
    """, unsafe_allow_html=True)
with col3:
     st.markdown("""
        <div class="card" style="min-height:260px;">
        <h3>3. Baisquare 👑</h3>
        <p><b>Android Native</b></p>
        <p><b>Team Lead</b></p>
        <p>Overall Frontend + API</p>
        </div>
        """, unsafe_allow_html=True)
    
# --- ROW 2 ---
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
        <div class="card" style="min-height:260px;">
        <h3>4. mFirst</h3>
        <p><b>Android</b></p>
        <p>Proud Musician | DreamRunners</p>
        <p>Kural | MCA Gold</p>
        <p>Frontend + API</p>
        </div>
        """, unsafe_allow_html=True)
with col2:
    st.markdown("""
        <div class="card" style="min-height:260px;">
        <h3>5. mPathy 🏆</h3>
        <p><b>Android Native</b></p>
        <p>Module Level</p>
        <p><b>Best Android Developer</b></p>
        </div>
        """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="card" style="min-height:260px;">
    <h3>6. MedActive</h3>
    <p><b>Android Native</b></p>
    <p>Module Level</p>
    <p>Frontend + API</p>
    </div>
    """, unsafe_allow_html=True)

# --- ROW 3 ---
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
        <div class="card" style="min-height:260px;">
        <h3>7. CerberTalk</h3>
        <p><b>Android Native</b></p>
        <p>Module Level</p>
        <p>UI & Functionality</p>
        </div>
        """, unsafe_allow_html=True)
   
with col2:
     st.markdown("""
        <div class="card" style="min-height:260px;">
        <h3>8. LLM POC 🤖</h3>
        <p><b>TinyLlama</b></p>
        <p>React Native</p>
        <p>Sample Chatbot</p>
        <p>On-device AI</p>
        </div>
        """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="card" style="min-height:260px; background-color:#E8F5E9; border:2px dashed #66BB6A;">
    <h3>✨ More Coming...</h3>
    <p>13+ Years Journey</p>
    <p>Next Project Loading...</p>
    </div>
    """, unsafe_allow_html=True)

# ===== EDUCATION =====
st.subheader("🎓 Education")
st.markdown("""
<div class="card">
<h3>MCA - Master of Computer Applications</h3>
<p><b>University of Madras | 2013 | First Class with Distinction </b></p>
<h3>B.Sc Computer Science</h3>
<p><b>AVC, University of Madras | 2010 | First Class with Distinction| Department Topper 🥇</b></p>
</div>
""", unsafe_allow_html=True)

# ===== ACHIEVEMENTS =====
st.subheader("🏆 Achievements")
st.markdown("""
<div class="card">
<p>🏆 <b>Best Android Developer Award</b> - NASO Technologies - For mPathy</p>
<p>🥇 <b>Department Topper - MCA</b> - University of Madras</p>
<p>🎓 <b>First Class with Distinction</b> - MCA & B.Sc</p>
<p>👩‍🏫 <b>Mentored 50+ Interns</b> - As Project Coordinator</p>
<p>📱 <b>13+ Years in IT</b> - Same Company Growth</p>
</div>
""", unsafe_allow_html=True)

# ===== CERTIFICATIONS =====
# ===== CERTIFICATES SECTION - 3 CERTIFICATES =====
st.markdown("## 🏆 Certificates & Achievements")
st.markdown("Verified Certificates - Click to View Original")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div style="background-color:#FFF3E0; padding:20px; border-radius:15px; text-align:center; border:2px solid #EF6C00; min-height:140px;">
    <h3 style="margin:0;">🐍 Great Learning</h3>
    <p style="margin:5px 0;"><b>Python Programming</b></p>
    <p style="font-size:13px; color:#555; margin:0;">ID: FWZMORXD</p>
    </div>
    """, unsafe_allow_html=True)
    st.link_button("🔍 Verify", "https://www.mygreatlearning.com/certificate/FWZMORXD", use_container_width=True)

with c2:
    st.markdown("""
    <div style="background-color:#E3F2FD; padding:20px; border-radius:15px; text-align:center; border:2px solid #1565C0; min-height:140px;">
    <h3 style="margin:0;">📈 Simplilearn</h3>
    <p style="margin:5px 0;"><b>Intro to Data Analytics</b></p>
    <p style="font-size:13px; color:#555; margin:0;">Course ID: 1217</p>
    </div>
    """, unsafe_allow_html=True)
    st.link_button("🔍 Verify", "https://www.simplilearn.com/skillup-certificate-landing?token=eyJjb3Vyc2VfaWQiOiIxMjE3IiwiY2VydGlmaWNhdGVfdXJsIjoiaHR0cHM6XC9cL2NlcnRpZmljYXRlcy5zaW1wbGljZG4ubmV0XC9zaGFyZVwvMTExMDEyMjhfMTEwMDA0NTNfMTc5NjAzNzI2MzY3OC5wbmciLCJ1c2VybmFtZSI6IlN1Z2FueWEgTXVudXN3YW15In0%3D&utm_source=shared-certificate&utm_medium=lms&utm_campaign=shared-certificate-promotion&referrer=https%3A%2F%2Flms.simplilearn.com%2Fcourses%2F3794%2FIntroduction-to-Data-Analytics%2Fcertificate%2Fdownload-skillup&%24web_only=true&_branch_match_id=1656991124408005621&_branch_referrer=H4sIAAAAAAAAA8soKSkottLXL87MLcjJ1EssKNDLyczL1k%2FVT8zwtjAMdk0ttUiyrytKTUstKsrMS49PKsovL04tsvXJzMtOTfHMAwDzIzZIQQAAAA%3D%3D", use_container_width=True)

with c3:
    st.markdown("""
    <div style="background-color:#E8F5E9; padding:20px; border-radius:15px; text-align:center; border:2px solid #2E7D32; min-height:140px;">
    <h3 style="margin:0;">🎓 Great Learning</h3>
    <p style="margin:5px 0;"><b>Python For Data Science</b></p>
    <p style="font-size:13px; color:#555; margin:0;">ID: YQVYJPCQ</p>
    </div>
    """, unsafe_allow_html=True)
    st.link_button("🔍 Verify", "https://www.mygreatlearning.com/certificate/YQVYJPCQ", use_container_width=True)

st.write("---")

st.subheader("📩 Connect With Me")

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("""
    <div class="card" style="align-items:center; text-align:center; min-height:150px;">
    <h3>🔗 LinkedIn</h3>
    <p>Let's Connect!</p>
    <a href="https://www.linkedin.com/in/suganya-munuswamy-798a4463/" target="_blank" style="background-color:#0A66C2; color:white; padding:8px 18px; border-radius:20px; text-decoration:none; font-weight:bold;">View Profile</a>
    </div>
    """, unsafe_allow_html=True)
with c2:
    st.markdown("""
    <div class="card" style="align-items:center; text-align:center; min-height:150px;">
    <h3>🐙 GitHub</h3>
    <p>Check My Code!</p>
    <a href="https://github.com/suganya283/" target="_blank" style="background-color:#24292F; color:white; padding:8px 18px; border-radius:20px; text-decoration:none; font-weight:bold;">View GitHub</a>
    </div>
    """, unsafe_allow_html=True)
with c3:
    st.markdown("""
    <div class="card" style="align-items:center; text-align:center; min-height:150px;">
    <h3>📩 Email</h3>
    <p>Let's Talk!</p>
    <a href="mailto:sugan.lakshna@email.com" style="background-color:#2E7D32; color:white; padding:8px 18px; border-radius:20px; text-decoration:none; font-weight:bold;">Email Me</a>
    </div>
    """, unsafe_allow_html=True)

st.write("---")
# Form - div wrap pannadha!
name = st.text_input("Your Name")
msg = st.text_area("Message")
if st.button("Send Message"):
    st.success(f"Thanks {name}! I will get back to you soon!")