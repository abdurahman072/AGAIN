import streamlit as st

# 1. Setup the Questions
questions = [
    {
        "q": "If p is True and q is False, what is p ∧ q?",
        "options": ["True", "False", "None"],
        "answer": "False"
    },
    {
        "q": "What is the contrapositive of 'If P, then Q'?",
        "options": ["If Q, then P", "If not Q, then not P", "If not P, then not Q"],
        "answer": "If not Q, then not P"
    },
]

st.title("AASTU Logic Quiz 🎓")

# 2. Initialize Session State
if 'idx' not in st.session_state:
    st.session_state.idx = 0
    st.session_state.score = 0

# 3. Game Logic
if st.session_state.idx < len(questions):
    item = questions[st.session_state.idx]
    
    st.write(f"### Question {st.session_state.idx + 1}")
    st.write(item["q"])
    
    user_choice = st.radio("Choose one:", item["options"], key=f"q_{st.session_state.idx}")
    
    if st.button("Submit Answer"):
        if user_choice == item["answer"]:
            st.success("Correct! 🎉")
            st.session_state.score += 1
        else:
            st.error(f"Wrong. The correct answer was {item['answer']}.")
        
        st.session_state.idx += 1
        st.rerun()

else:
    st.balloons()
    st.write(f"## Quiz Finished! Your Score: {st.session_state.score}/{len(questions)}")
    if st.button("Restart"):
        st.session_state.idx = 0
        st.session_state.score = 0
        st.rerun()