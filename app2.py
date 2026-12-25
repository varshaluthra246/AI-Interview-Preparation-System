import pandas as pd 
import streamlit as st 
import matplotlib.pyplot as plt 
from sklearn.tree import DecisionTreeClassifier
import random
import json

st.set_page_config(page_title="AI Interview Preparation System", layout="wide")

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
    <style>
    div[data-testid="stAlert"] {
        background-color: #E6D6FF !important;
        border: 1px solid #A855F7 !important;
        border-radius: 10px !important;
    }

    div[data-testid="stAlert"] p {
        color: #4B0082 !important;
    }

    div[data-testid="stAlert"] svg {
        fill: #6B21A8 !important;
    }
    </style>
    """, unsafe_allow_html=True)
    st.title("AI Interview Preparation System")

    st.markdown("""
    ### Crack Technical Interviews with AI-Powered Analysis

    Analyze your coding skills, detect weak areas, generate interview questions, and build a smart roadmap.
    """)

    col1, col2, col3 = st.columns(3)

    col1.metric("Student Practicing", "100+")
    col2.metric("Questions Available", "500+")
    col3.metric("Success Rate", "87%+")

    st.divider()
    
    st.subheader(" 🎯 What this system can do? ")

    col1, col2 = st.columns(2)

    with col1:
        st.info("📊 Skill Assessment")
        st.info("⚠️ Weak Topic Detection")
        st.info("🗺️ AI Learning Roadmap")

    with col2:
        st.info("💡 Interview Questions")
        st.info("📈 Progress Tracking")
        st.info("🤖 AI Readiness Prediction")

    st.divider()

    st.success("Start Your Preparation Journey Today")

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