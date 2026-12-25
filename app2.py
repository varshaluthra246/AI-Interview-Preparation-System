import pandas as pd 
import streamlit as st 
import matplotlib.pyplot as plt 
from sklearn.tree import DecisionTreeClassifier
import random
import json

st.set_page_config(page_title="AI Interview Preparation System", layout="wide")

# Professional UI Theme
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F4F6FB;
    font-family: 'Inter', 'Segoe UI', sans-serif;
    color: #17233D;
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #111C35 0%,
        #1E3155 100%
    );
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Main heading */
h1 {
    color: #17233D !important;
    font-size: 2.35rem !important;
    font-weight: 800 !important;
    letter-spacing: -1px;
}

h2, h3 {
    color: #243B64 !important;
    font-weight: 700 !important;
}

/* Paragraphs */
p, label {
    color: #475569;
    font-size: 15px;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E2E8F0;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 4px 15px rgba(30, 41, 59, 0.05);
}

div[data-testid="stMetricLabel"] {
    color: #64748B !important;
    font-weight: 600;
}

div[data-testid="stMetricValue"] {
    color: #6D5AE6 !important;
    font-weight: 800;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(
        90deg,
        #6656D9,
        #8B5CF6
    );
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 24px;
    font-weight: 700;
    transition: 0.3s;
    box-shadow: 0 4px 12px rgba(109, 90, 230, 0.2);
}

.stButton > button:hover {
    background: linear-gradient(
        90deg,
        #5141C5,
        #7044D8
        color: white !important;
    );
    transform: translateY(-2px);
    box-shadow: 0 6px 18px rgba(109, 90, 230, 0.3);
}

/* Input fields */
.stTextInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    border-radius: 9px;
    border: 1px solid #CBD5E1;
}

/* Slider */
.stSlider [data-baseweb="slider"] {
    color: #7257E8;
}

/* Information boxes */
div[data-testid="stAlert"] {
    border-radius: 12px;
    border: none;
}

/* Dataframes */
div[data-testid="stDataFrame"] {
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    overflow: hidden;
}

/* Dividers */
hr {
    border-color: #E2E8F0;
}

/* Radio navigation */
section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 10px;
}

section[data-testid="stSidebar"] div[role="radio"] {
    background: rgba(255,255,255,0.06);
    border-radius: 8px;
    padding: 9px;
}

</style>
""", unsafe_allow_html=True)

# Read question bank
with open("questions.json", "r") as file:
    question_bank = json.load(file)

#read question.json file

with open("questions.json","r") as file:
    question_bank = json.load(file)

st.sidebar.title("AI interview Preparation")

menu = st.sidebar.radio("Navigation",
["Home","Student Profile","Skill Assessment","Dashboard","AI Roadmap","Interview Questions",
"Progress Tracker"])

if 'scores' not in st.session_state:
    st.session_state.scores = {}

if 'student_name' not in st.session_state:
    st.session_state.student_name = ""

if 'role' not in st.session_state:
    st.session_state.student_name = ""


if menu == "Home":

    st.markdown("""
    <div style="
        background: linear-gradient(120deg,#ffffff,#ffffff,#7257E8);
        padding: 40px;
        border-radius: 18px;
        margin-bottom: 25px;
    ">
        <h1 style="color:white !important;
        font-size:36px !important;">
            Welcome to AI Interview Preparation 🚀
        </h1>

       
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📊 Platform Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Students Practicing", "100+")
    col2.metric("Questions Available", "500+")
    col3.metric("Success Rate", "87%+")

    st.divider()

    st.subheader("✨ Explore Your Preparation Tools")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📊 **Skill Assessment**\n\n"
                "Evaluate your technical knowledge.")
        st.info("⚠️ **Weak Topic Detection**\n\n"
                "Identify topics that need improvement.")
        st.info("🗺️ **AI Learning Roadmap**\n\n"
                "Build a structured learning plan.")

    with col2:
        st.info("💡 **Interview Questions**\n\n"
                "Practice questions by difficulty.")
        st.info("📈 **Progress Tracking**\n\n"
                "Monitor your learning progress.")
        st.info("🤖 **Readiness Prediction**\n\n"
                "Estimate your interview readiness.")

    st.divider()

    st.success(
        "🎯 Your placement preparation journey starts here!"
    )

elif menu == "Student Profile":
    st.title("Student Profile")
    name = st.text_input("Enter Your Name:")
    role = st.selectbox("Preferred Role",["Frontend Developer","Backend Developer","Full Stack Developer",
    "Data Analyst","ML Engineer"])

    branch = st.selectbox("Branch",["BCA","MCA","BTech","BSc (IT)","MSc (IT)"])

    year = st.selectbox("Year",["1st Year","2nd Year","3rd Year","Final Year"])

    if st.button("Save Profile"):
        st.session_state.student_name = name
        st.session_state.role = role
        st.success("Profile Saved Successfully!")

elif menu == "Skill Assessment":
    st.title("💡 Skill Assessment")
    st.markdown("Rate Yourself out of 100")

    arrays = st.slider("Arrays",0,100,50)
    linked_list = st.slider("Linked List",0,100,50)
    stack = st.slider("Stack",0,100,50)
    queue = st.slider("Queue",0,100,50)
    dbms = st.slider("DBMS",0,100,50)
    os = st.slider("Operating System",0,100,50)

    if st.button("Analyze Skills"):
        st.session_state.scores = {
            "Arrays":arrays,
            "Linked List": linked_list,
            "Stack" : stack,
            "Queue" : queue,
            "DBMS" : dbms,
            "OS" : os 
        }
        st.success("Skills Analysis Completed.")

elif menu == "Dashboard":
    st.title("Dashboard Analysis")
    
    if not st.session_state.scores:
        st.warning("Please Complete Skill Assessment First")
    
    else:
        scores = st.session_state.scores

        df = pd.DataFrame({"Topic":list(scores.keys()), "Scores":list(scores.values())})

        col1,col2,col3 = st.columns(3)

        avg_scores = sum(scores.values())/len(scores)

        weak_topics = [k for k , v in scores.items() if v < 50]
        strong_topics = [k for k , v in scores.items() if v >= 75]

        col1.metric("Average Score: ", f"{avg_scores: .2f}%")
        col2.metric("Weak Score: ", len(weak_topics))
        col3.metric("Strong Score: ", len(strong_topics))

        st.subheader("Topic Performance")
        
        fig, ax = plt.subplots(figsize = (5, 2.5))
        ax.bar(df['Topic'], df['Scores'], color='orange')
        plt.xticks(rotation=20)
        st.pyplot(fig)

        st.subheader("Weak Topic Detection")

        if weak_topics:
            for topic in weak_topics:
                st.error(f"Weak Topic: {topic}")
        
        else:
            st.success("No Weak Topics detected")

        st.subheader("Strong Topics")

        if strong_topics:
            for topic in strong_topics:
                st.error(f"Strong Topic: {topic}")
        
        else:
            st.success("No Strong Topics detected")

elif menu == "AI Roadmap":
    st.title("AI Learning Roadmap")

    if not st.session_state.scores:
        st.warning("Please Complete Skill Assessment first")
    
    else:
        scores = st.session_state.scores
        weak_topics = [k for k, v in scores.items() if v < 50]
        if not weak_topics:
            st.success("Excellent Performance! Keep Practicing advanced problems.")
        
        else:
            for topic in weak_topics:
                st.subheader(f" 📚 {topic} RoadMap")
                if topic == "Arrays":
                    st.write("Week 1 :- Array Basics")
                    st.write("Week 2 :- Sliding Window")
                    st.write("Week 3 :- Prefix Sum")
                    st.write("Week 4 :- Leetcode Problems")
                
                elif topic == "Linked List":
                    st.write("Week 1 :- Linked List Basics")
                    st.write("Week 2 :- Reverse Linked List")
                    st.write("Week 3 :- Fast & Slow Pointer")
                    st.write("Week 4 :- Interview Problems")
                
                elif topic == "Stack":
                    st.write("Week 1 :- Stack Basics")
                    st.write("Week 2 :- Monotonic Stack")
                    st.write("Week 3 :- Expression Evaluation")
                    st.write("Week 4 :- Advanced Problems")
                
                elif topic == "Queue":
                    st.write("Week 1 :- Queue Basics")
                    st.write("Week 2 :- Circular Queue")
                    st.write("Week 3 :- Priority Queue")
                    st.write("Week 4 :- Graph Applications")
                
                elif topic == "DBMS":
                    st.write("Week 1 :- SQL Basics")
                    st.write("Week 2 :- Joins ")
                    st.write("Week 3 :- Normalization")
                    st.write("Week 4 :- Transactions and Indexing")
                
                elif topic == "OS":
                    st.write("Week 1 :- Process & Thread")
                    st.write("Week 2 :- Scheduling ")
                    st.write("Week 3 :- Deadlock")
                    st.write("Week 4 :- Memory Management")


elif menu == "Interview Questions":
    st.title("Interview Question Generator")

    topic = st.selectbox("Select Topic: ", list(question_bank.keys()))

    difficulty = st.selectbox("Difficulty",["Easy","Medium","Hard"])

    if st.button("Generate Questions"):
        questions = random.sample(question_bank[topic],3)
        st.subheader(f"{difficulty} Level Questions")

        for i,q in enumerate(questions, start = 1):
            st.write(f"{i}.{q}")

elif menu == "Progress Tracker":
    st.title("Progress Tracker")

    if not st.session_state.scores:
        st.warning("Please Complete Assessment Session first")

    else:
        scores = st.session_state.scores
        progress_df = pd.DataFrame({'Topic':list(scores.keys()), 
        'Current Score': list(scores.values()),
        'Target Score': [100] * len(scores)
        })

        st.dataframe(progress_df)

        st.subheader("Interview Readiness")

        avg_score = sum(scores.values()) / len(scores)

        X = [[20],[35],[45],[55],[65],[75],[85],[95]]
        y = ['Low','Low','Medium','Medium','Good','Good','Excellent','Excellent']

        model = DecisionTreeClassifier()
        model.fit(X,y)
        Prediction = model.predict([[avg_score]])

        st.success(f"Interview Readiness Level: {Prediction[0]}")

        if Prediction[0] == 'Low':
            st.error("You need strong Preparation before Placements")

        elif Prediction[0] == 'Medium':
            st.error("You are improving but still need practice")
        
        elif Prediction[0] == 'Good':
            st.error("Good Preparation Level. Keep practicing")
        else:
            st.success("Excellent preparation level")
