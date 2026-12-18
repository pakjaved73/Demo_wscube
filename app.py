
import streamlit as st

st.set_page_config(
    page_title="CSWIP 3.1 MCQ Test",
    page_icon="🔥"
)

st.title("🔥 CSWIP 3.1 Welding Inspector")
st.subheader("MCQ Practice Test")

st.write("Test your welding inspection knowledge.")

questions = [
    {
        "question": "What does WPS stand for?",
        "options": [
            "Welding Procedure Specification",
            "Welding Process System",
            "Welding Production Standard",
            "Welding Practice Sheet"
        ],
        "answer": "Welding Procedure Specification"
    },
    {
        "question": "What is the full form of NDT?",
        "options": [
            "Non Destructive Testing",
            "New Design Technique",
            "Non Direct Test",
            "None of These"
        ],
        "answer": "Non Destructive Testing"
    },
    {
        "question": "Which defect is caused by excessive welding current?",
        "options": [
            "Porosity",
            "Undercut",
            "Crack",
            "Slag Inclusion"
        ],
        "answer": "Undercut"
    },
    {
        "question": "What does PQR stand for?",
        "options": [
            "Procedure Qualification Record",
            "Production Quality Report",
            "Process Quality Record",
            "Procedure Quality Rules"
        ],
        "answer": "Procedure Qualification Record"
    },
    {
        "question": "Which test is used to detect surface cracks?",
        "options": [
            "Radiographic Testing",
            "Ultrasonic Testing",
            "Dye Penetrant Testing",
            "Tensile Testing"
        ],
        "answer": "Dye Penetrant Testing"
    }
]

with st.form("mcq_form"):
    answers = []

    for i, q in enumerate(questions):
        st.write(f"### Question {i+1}")
        st.write(q["question"])

        selected = st.radio(
            "Select your answer:",
            q["options"],
            index=None,
            key=f"q{i}"
        )
        answers.append(selected)

    submitted = st.form_submit_button("Submit Test")

if submitted:
    score = 0

    for i, q in enumerate(questions):
        if answers[i] == q["answer"]:
            score += 1

    st.success(f"Your Score: {score}/{len(questions)}")

    for i, q in enumerate(questions):
        if answers[i] == q["answer"]:
            st.write(f"✅ Question {i+1}: Correct")
        else:
            st.write(f"❌ Question {i+1}: Incorrect")
            st.write(f"Correct Answer: {q['answer']}")
