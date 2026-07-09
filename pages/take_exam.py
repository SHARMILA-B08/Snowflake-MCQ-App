import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Take Exam",
    page_icon="📝",
    layout="wide"
)

load_css()

# ==================================================
# LOGIN CHECK
# ==================================================

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.switch_page("app.py")

if st.session_state.role != "Student":
    st.error("Access Denied")
    st.stop()

# ==================================================
# DATABASE
# ==================================================

conn = get_connection()
cur = conn.cursor()

student_id = st.session_state.user_id

st.title("📝 Take Examination")
st.markdown("---")

# ==================================================
# LOAD ASSIGNED EXAMS
# ==================================================

cur.execute("""
SELECT
E.EXAM_ID,
E.EXAM_NAME
FROM ASSIGNED_EXAMS A
JOIN EXAMS E
ON A.EXAM_ID = E.EXAM_ID
WHERE A.STUDENT_ID=%s
ORDER BY E.EXAM_NAME
""", (student_id,))

exam_rows = cur.fetchall()

if len(exam_rows) == 0:
    st.info("No exams assigned.")
    st.stop()

exam_dict = {
    row[1]: row[0]
    for row in exam_rows
}

selected_exam = st.selectbox(
    "Select Exam",
    list(exam_dict.keys())
)

exam_id = exam_dict[selected_exam]

# ==================================================
# LOAD QUESTIONS
# ==================================================

cur.execute("""
SELECT
Q.QUESTION_ID,
Q.QUESTION_TEXT,
Q.OPTION_A,
Q.OPTION_B,
Q.OPTION_C,
Q.OPTION_D,
Q.CORRECT_OPTION

FROM QUESTIONS Q

JOIN EXAM_QUESTIONS EQ
ON Q.QUESTION_ID=EQ.QUESTION_ID

WHERE EQ.EXAM_ID=%s

ORDER BY Q.QUESTION_ID
""", (exam_id,))

questions = cur.fetchall()

st.markdown("---")

answers = {}

for q in questions:

    st.subheader(q[1])

    answers[q[0]] = st.radio(

        "Choose your answer",

        ["A", "B", "C", "D"],

        format_func=lambda x: {
            "A": f"A. {q[2]}",
            "B": f"B. {q[3]}",
            "C": f"C. {q[4]}",
            "D": f"D. {q[5]}"
        }[x],

        key=f"q{q[0]}"
    )

    st.markdown("---")

# ==================================================
# SUBMIT
# ==================================================

if st.button("✅ Submit Exam", use_container_width=True):

    score = 0

    for q in questions:

        if answers[q[0]] == q[6]:
            score += 1

    total = len(questions)

    percentage = round((score / total) * 100, 2)

    status = "PASS" if percentage >= 50 else "FAIL"

    cur.execute("""
    INSERT INTO RESULTS
    (
        EXAM_ID,
        STUDENT_ID,
        SCORE,
        TOTAL_MARKS,
        PERCENTAGE,
        STATUS
    )
    VALUES
    (
        %s,%s,%s,%s,%s,%s
    )
    """,
    (
        exam_id,
        student_id,
        score,
        total,
        percentage,
        status
    ))

    conn.commit()

    st.success("Exam Submitted Successfully!")

    st.metric("Score", f"{score}/{total}")
    st.metric("Percentage", f"{percentage}%")
    st.metric("Result", status)

# ==================================================
# BACK
# ==================================================

st.markdown("---")

if st.button("⬅ Back to Dashboard", use_container_width=True):
    st.switch_page("pages/student_dashboard.py")

cur.close()
conn.close()