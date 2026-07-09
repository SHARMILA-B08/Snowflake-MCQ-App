import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Manage Questions",
    page_icon="❓",
    layout="wide"
)

load_css()

# ==================================================
# LOGIN CHECK
# ==================================================

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.switch_page("app.py")

if st.session_state.role != "Teacher":
    st.error("Access Denied")
    st.stop()

# ==================================================
# DATABASE
# ==================================================

conn = get_connection()
cur = conn.cursor()

# ==================================================
# HEADER
# ==================================================

st.title("❓ Question Management")
st.markdown("---")

# ==================================================
# ADD QUESTION
# ==================================================

st.subheader("➕ Add New Question")

with st.form("question_form"):

    question = st.text_area("Question")

    option_a = st.text_input("Option A")
    option_b = st.text_input("Option B")
    option_c = st.text_input("Option C")
    option_d = st.text_input("Option D")

    correct = st.selectbox(
        "Correct Answer",
        ["A", "B", "C", "D"]
    )

    timer = st.number_input(
        "Question Timer (Seconds)",
        min_value=5,
        max_value=120,
        value=15
    )

    submit = st.form_submit_button("Add Question")

if submit:

    if question == "":
        st.warning("Question cannot be empty.")

    else:

        cur.execute("""
        INSERT INTO QUESTIONS
        (
            QUESTION_TEXT,
            OPTION_A,
            OPTION_B,
            OPTION_C,
            OPTION_D,
            CORRECT_OPTION,
            QUESTION_TIMER,
            CREATED_BY
        )
        VALUES
        (
            %s,%s,%s,%s,%s,%s,%s,%s
        )
        """,
        (
            question,
            option_a,
            option_b,
            option_c,
            option_d,
            correct,
            timer,
            st.session_state.user_id
        ))

        conn.commit()

        st.success("Question Added Successfully")

        st.rerun()

# ==================================================
# VIEW QUESTIONS
# ==================================================

st.markdown("---")
st.subheader("📋 Question Bank")

cur.execute("""
SELECT
QUESTION_ID,
QUESTION_TEXT,
OPTION_A,
OPTION_B,
OPTION_C,
OPTION_D,
CORRECT_OPTION,
QUESTION_TIMER
FROM QUESTIONS
ORDER BY QUESTION_ID
""")

rows = cur.fetchall()

if rows:

    st.dataframe(
        rows,
        use_container_width=True
    )

else:

    st.info("No Questions Available")

# ==================================================
# UPDATE QUESTION
# ==================================================

st.markdown("---")

st.subheader("✏ Update Question")

question_id = st.number_input(
    "Question ID",
    min_value=1,
    step=1
)

new_question = st.text_area("New Question")

new_correct = st.selectbox(
    "Correct Option",
    ["A","B","C","D"],
    key="update"
)

if st.button("Update Question"):

    cur.execute("""
    UPDATE QUESTIONS

    SET
        QUESTION_TEXT=%s,
        CORRECT_OPTION=%s

    WHERE QUESTION_ID=%s
    """,
    (
        new_question,
        new_correct,
        question_id
    ))

    conn.commit()

    st.success("Question Updated")

    st.rerun()

# ==================================================
# DELETE QUESTION
# ==================================================

st.markdown("---")

st.subheader("🗑 Delete Question")

delete_id = st.number_input(
    "Delete Question ID",
    min_value=1,
    step=1,
    key="delete"
)

if st.button("Delete Question"):

    cur.execute("""
    DELETE FROM EXAM_QUESTIONS
    WHERE QUESTION_ID=%s
    """,(delete_id,))

    cur.execute("""
    DELETE FROM QUESTIONS
    WHERE QUESTION_ID=%s
    """,(delete_id,))

    conn.commit()

    st.success("Question Deleted Successfully")

    st.rerun()

# ==================================================
# BACK BUTTON
# ==================================================

st.markdown("---")

if st.button("⬅ Back to Dashboard"):

    st.switch_page("pages/teacher_dashboard.py")

cur.close()
conn.close()