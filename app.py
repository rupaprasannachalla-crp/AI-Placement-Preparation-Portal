import streamlit as st
from PyPDF2 import PdfReader

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Placement Preparation Portal",
    page_icon="🎯",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "quiz_score" not in st.session_state:
    st.session_state.quiz_score = 0

if "users" not in st.session_state:
    st.session_state.users = {
        "admin": "1234"
    }

# ---------------- SIDEBAR ----------------

st.sidebar.title("🎯 Placement Portal")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Login",
        "Home",
        "Resume Analyzer",
        "Quiz",
        "Interview Questions",
        "Roadmap Generator",
        "Placement Tips",
        "Learning Resources"
    ]
)

if st.session_state.logged_in:
    st.sidebar.success("✅ Logged In")
    if st.sidebar.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.rerun()

# ---------------- LEARNING RESOURCES ----------------

if menu == "Learning Resources":
    if not st.session_state.logged_in:
        st.warning("⚠️ Please Login First")
        st.stop()

    st.header("📚 Learning Resources")
    st.subheader("Programming")
    st.link_button("🐍 Learn Python", "https://www.w3schools.com/python/")
    st.link_button("☕ Learn Java", "https://www.w3schools.com/java/")

    st.subheader("Web Development")
    st.link_button("🌐 Learn HTML", "https://www.w3schools.com/html/")
    st.link_button("🎨 Learn CSS", "https://www.w3schools.com/css/")
    st.link_button("⚡ Learn JavaScript", "https://www.w3schools.com/js/")

    st.subheader("Database")
    st.link_button("🗄️ Learn SQL", "https://www.w3schools.com/sql/")

    st.subheader("Interview Preparation")
    st.link_button("💼 InterviewBit", "https://www.interviewbit.com/")
    st.link_button("🧠 GeeksforGeeks", "https://www.geeksforgeeks.org/")
    st.link_button("📘 LeetCode", "https://leetcode.com/")

# ---------------- LOGIN ----------------

elif menu == "Login":
    st.title("🔐 Student Login Portal")
    option = st.selectbox("Choose Option", ["Login", "Signup"])

    if option == "Signup":
        st.subheader("Create New Account")
        new_user = st.text_input("Create Username")
        new_pass = st.text_input("Create Password", type="password")

        if st.button("Signup"):
            if new_user and new_pass:
                st.session_state.users[new_user] = new_pass
                st.success("Account Created Successfully ✅")
                st.info("Now login using your new account.")
            else:
                st.warning("Please enter username and password.")
    else:
        st.subheader("Login")
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            if username in st.session_state.users and st.session_state.users[username] == password:
                st.session_state.logged_in = True
                st.success(f"Welcome {username} 🎉")
                st.balloons()
                st.info("✅ Login successful. Please click Home from the sidebar.")
            else:
                st.error("Invalid Username or Password ❌")

# ---------------- HOME ----------------

elif menu == "Home":
    if not st.session_state.logged_in:
        st.warning("⚠️ Please Login First")
        st.stop()

    st.title("🎯 AI Placement Preparation Portal")
    name = st.text_input("Enter Your Name")
    if name:
        st.success(f"Welcome {name}")

    st.markdown("---")
    st.subheader("📊 Dashboard")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Quiz Questions", "5")
    col2.metric("Interview Questions", "10")
    col3.metric("Roadmaps", "4")
    col4.metric("Last Quiz Score", st.session_state.quiz_score)

    st.markdown("---")
    st.subheader("Project Features")
    st.write("✅ Resume Analysis")
    st.write("✅ Skill Detection")
    st.write("✅ Aptitude Quiz")
    st.write("✅ Interview Preparation")
    st.write("✅ Career Roadmap")
    st.write("✅ Placement Tips")

    st.info("This portal helps students prepare for placements through resume analysis, quizzes, interview preparation and career roadmaps.")

# ---------------- RESUME ANALYZER ----------------

elif menu == "Resume Analyzer":
    if not st.session_state.logged_in:
        st.warning("⚠️ Please Login First")
        st.stop()

    st.header("📄 AI Resume Analyzer")
    uploaded_file = st.file_uploader("Upload Resume PDF", type=["pdf"])

    if uploaded_file is not None:
        pdf = PdfReader(uploaded_file)
        text = ""
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text

        st.subheader("Resume Preview")
        st.text_area("Content", text[:2000], height=250)

        skills = ["Python", "Java", "SQL", "HTML", "CSS", "JavaScript", "React", "Machine Learning", "DBMS", "Data Structures"]
        score = 0
        missing_skills = []

        st.subheader("✅ Detected Skills")
        for skill in skills:
            if skill.lower() in text.lower():
                st.success(skill)
                score += 10
            else:
                missing_skills.append(skill)

        st.subheader(f"📊 Resume Score : {score}/100")
        st.progress(score / 100)
        st.markdown("---")

        st.subheader("💡 Resume Suggestions")
        if score >= 80:
            st.success("Excellent Resume! Placement ready.")
        elif score >= 50:
            st.info("Good Resume. Add more projects, certifications and internships.")
        else:
            st.error("Improve your resume by adding technical skills, projects and certifications.")

        st.markdown("---")
        st.subheader("🎯 Skill Gap Analysis")
        if len(missing_skills) == 0:
            st.success("Excellent! All listed skills are present in your resume.")
        else:
            st.write("Consider learning the following skills:")
            for skill in missing_skills:
                st.warning(skill)

        st.markdown("---")
        st.subheader("🎯 Recommended Career Path")
        resume_text = text.lower()
        if "machine learning" in resume_text or "python" in resume_text:
            st.success("Recommended Career: AI / ML Engineer")
        elif "html" in resume_text and "css" in resume_text:
            st.success("Recommended Career: Web Developer")
        elif "sql" in resume_text:
            st.success("Recommended Career: Data Analyst")
        elif "java" in resume_text:
            st.success("Recommended Career: Java Developer")
        else:
            st.info("Explore Web Development, Data Science or Software Development.")

# ---------------- QUIZ ----------------

elif menu == "Quiz":
    if not st.session_state.logged_in:
        st.warning("⚠️ Please Login First")
        st.stop()

    st.header("📝 Placement Quiz")
    
    q1 = st.radio("1. Python is a?", ["Programming Language", "Database", "Browser"])
    q2 = st.radio("2. HTML stands for?", ["Hyper Text Markup Language", "High Text Machine Language", "Home Tool Markup Language"])
    q3 = st.radio("3. SQL is used for?", ["Database", "Gaming", "Drawing"])
    q4 = st.radio("4. CPU stands for?", ["Central Processing Unit", "Computer Processing Unit", "Control Process Unit"])
    q5 = st.radio("5. RAM is?", ["Memory", "Browser", "Software"])

    if st.button("Submit Quiz"):
        score = 0
        if q1 == "Programming Language":
            score += 1
        if q2 == "Hyper Text Markup Language":
            score += 1
        if q3 == "Database":
            score += 1
        if q4 == "Central Processing Unit":
            score += 1
        if q5 == "Memory":
            score += 1

        st.session_state.quiz_score = score
        st.success(f"🎉 Your Score : {score}/5")
        
        percentage = (score / 5) * 100
        st.metric("Quiz Percentage", f"{percentage}%")
        st.progress(percentage / 100)

        if percentage >= 80:
            st.success("Excellent Performance 🔥")
        elif percentage >= 60:
            st.info("Good Performance 👍")
        else:
            st.warning("Need More Practice 📚")
            
        st.markdown("---")
        st.subheader("🏆 Certificate Eligibility")
        if percentage >= 80:
            st.success("Congratulations! You are eligible for a Certificate.")
        else:
            st.warning("Score 80% or above to become certificate eligible.")

# ---------------- INTERVIEW QUESTIONS ----------------

elif menu == "Interview Questions":
    if not st.session_state.logged_in:
        st.warning("⚠️ Please Login First")
        st.stop()

    st.header("💼 Interview Preparation")
    category = st.selectbox("Choose Category", ["HR", "Python", "DBMS", "CN", "OS"])

    if category == "HR":
        questions = ["Tell me about yourself", "Why should we hire you?", "What are your strengths?", "What are your weaknesses?", "Where do you see yourself in 5 years?"]
    elif category == "Python":
        questions = ["What is List?", "Difference between List and Tuple?", "What is OOP?", "What is a Dictionary?", "What are Functions?"]
    elif category == "DBMS":
        questions = ["What is DBMS?", "What is Primary Key?", "What is Foreign Key?", "What is Normalization?", "Difference between SQL and NoSQL?"]
    elif category == "CN":
        questions = ["What is IP Address?", "What is DNS?", "What is HTTP?", "What is TCP/IP?", "Difference between Hub and Switch?"]
    else:
        questions = ["What is Operating System?", "What is Process?", "What is Thread?", "Difference between Process and Thread?", "What is Deadlock?"]

    st.subheader("Interview Questions")
    for q in questions:
        st.write("✅", q)

# ---------------- ROADMAP GENERATOR ----------------

elif menu == "Roadmap Generator":
    if not st.session_state.logged_in:
        st.warning("⚠️ Please Login First")
        st.stop()

    st.header("🛣️ Career Roadmap Generator")
    option = st.selectbox("Select Career Path", ["Python Developer", "Web Developer", "Data Science", "AI / ML Engineer"])

    if option == "Python Developer":
        st.success("1️⃣ Learn Python Basics")
        st.success("2️⃣ OOP Concepts")
        st.success("3️⃣ Data Structures & Algorithms")
        st.success("4️⃣ Build Projects")
        st.success("5️⃣ Internship")
        st.success("6️⃣ Placement Preparation")
    elif option == "Web Developer":
        st.success("1️⃣ Learn HTML")
        st.success("2️⃣ Learn CSS")
        st.success("3️⃣ Learn JavaScript")
        st.success("4️⃣ Learn React")
        st.success("5️⃣ Build Projects")
        st.success("6️⃣ Apply for Internships")
    elif option == "Data Science":
        st.success("1️⃣ Learn Python")
        st.success("2️⃣ Learn Pandas")
        st.success("3️⃣ Learn NumPy")
        st.success("4️⃣ Learn Machine Learning")
        st.success("5️⃣ Build Data Science Projects")
        st.success("6️⃣ Internship & Placements")
    else:
        st.success("1️⃣ Learn Python")
        st.success("2️⃣ Statistics")
        st.success("3️⃣ Machine Learning")
        st.success("4️⃣ Deep Learning")
        st.success("5️⃣ AI Projects")
        st.success("6️⃣ Placement Preparation")

# ---------------- PLACEMENT TIPS ----------------

elif menu == "Placement Tips":
    if not st.session_state.logged_in:
        st.warning("⚠️ Please Login First")
        st.stop()

    st.header("💡 Placement Tips")
    st.success("📄 Build a Strong Resume")
    st.success("💻 Practice Coding Daily")
    st.success("📝 Prepare Aptitude Questions")
    st.success("🎤 Improve Communication Skills")
    st.success("📚 Learn DBMS, CN and OS Concepts")
    st.success("🚀 Complete 2-3 Good Projects")
    st.success("🤝 Attend Mock Interviews")
    st.success("🔗 Maintain an Updated LinkedIn Profile")

    st.markdown("---")
    st.subheader("🔥 Final Placement Checklist")
    st.checkbox("Resume Ready")
    st.checkbox("LinkedIn Updated")
    st.checkbox("Projects Completed")
    st.checkbox("Aptitude Preparation")
    st.checkbox("Technical Interview Preparation")
    st.checkbox("HR Interview Preparation")
    st.balloons()