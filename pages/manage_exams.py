import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Manage Exams",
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

st.title("📝 Exam Management")
st.markdown("---")

# ==================================================
# CREATE EXAM
# ==================================================

st.subheader("➕ Create New Exam")

exam_name = st.text_input("Exam Name")

duration = st.number_input(
    "Exam Duration (Minutes)",
    min_value=10,
    max_value=180,
    value=30
)

# Load Questions
cur.execute("""
SELECT QUESTION_ID, QUESTION_TEXT
FROM QUESTIONS
ORDER BY QUESTION_ID
""")

questions = cur.fetchall()

question_map = {
    f"{q[0]} - {q[1][:60]}": q[0]
    for q in questions
}

selected_questions = st.multiselect(
    "Select Questions",
    list(question_map.keys())
)

if st.button("Create Exam", use_container_width=True):

    if exam_name == "":
        st.warning("Please enter exam name.")

    elif len(selected_questions) == 0:
        st.warning("Please select at least one question.")

    else:

        cur.execute("""
        INSERT INTO EXAMS
        (
            EXAM_NAME,
            TOTAL_TIME,
            CREATED_BY
        )
        VALUES
        (
            %s,%s,%s
        )
        """,
        (
            exam_name,
            duration,
            st.session_state.user_id
        ))

        conn.commit()

        cur.execute("""
        SELECT MAX(EXAM_ID)
        FROM EXAMS
        """)

        exam_id = cur.fetchone()[0]

        for item in selected_questions:

            cur.execute("""
            INSERT INTO EXAM_QUESTIONS
            (
                EXAM_ID,
                QUESTION_ID
            )
            VALUES
            (
                %s,%s
            )
            """,
            (
                exam_id,
                question_map[item]
            ))

        conn.commit()

        st.success("✅ Exam Created Successfully")

        st.rerun()

# ==================================================
# VIEW EXAMS
# ==================================================

st.markdown("---")

st.subheader("📋 Existing Exams")

cur.execute("""
SELECT
EXAM_ID,
EXAM_NAME,
TOTAL_TIME
FROM EXAMS
ORDER BY EXAM_ID
""")

rows = cur.fetchall()

if rows:

    st.dataframe(
        rows,
        use_container_width=True
    )

else:

    st.info("No Exams Available")

# ==================================================
# DELETE EXAM
# ==================================================

st.markdown("---")

st.subheader("🗑 Delete Exam")

delete_exam = st.number_input(
    "Exam ID",
    min_value=1,
    step=1
)

if st.button("Delete Exam", use_container_width=True):

    cur.execute("""
    DELETE FROM EXAM_QUESTIONS
    WHERE EXAM_ID=%s
    """, (delete_exam,))

    cur.execute("""
    DELETE FROM ASSIGNED_EXAMS
    WHERE EXAM_ID=%s
    """, (delete_exam,))

    cur.execute("""
    DELETE FROM RESULTS
    WHERE EXAM_ID=%s
    """, (delete_exam,))

    cur.execute("""
    DELETE FROM EXAMS
    WHERE EXAM_ID=%s
    """, (delete_exam,))

    conn.commit()

    st.success("✅ Exam Deleted Successfully")

    st.rerun()

# ==================================================
# BACK BUTTON
# ==================================================

st.markdown("---")

if st.button("⬅ Back to Dashboard", use_container_width=True):

    st.switch_page("pages/teacher_dashboard.py")

cur.close()
conn.close()