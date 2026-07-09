import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Exam Results",
    page_icon="📊",
    layout="wide"
)

load_css()

# ==================================================
# LOGIN CHECK
# ==================================================

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("Please login first.")
    st.switch_page("app.py")

# ==================================================
# DATABASE
# ==================================================

conn = get_connection()
cur = conn.cursor()

st.title("📊 Examination Results")
st.markdown("---")

# ==================================================
# TEACHER VIEW
# ==================================================

if st.session_state.role == "Teacher":

    st.subheader("All Student Results")

    cur.execute("""
    SELECT
        R.RESULT_ID,
        U.NAME,
        E.EXAM_NAME,
        R.SCORE,
        R.TOTAL_MARKS,
        R.PERCENTAGE,
        R.STATUS

    FROM RESULTS R

    JOIN USERS U
        ON R.STUDENT_ID = U.USER_ID

    JOIN EXAMS E
        ON R.EXAM_ID = E.EXAM_ID

    ORDER BY R.RESULT_ID DESC
    """)

    rows = cur.fetchall()

    if rows:

        st.dataframe(
            rows,
            use_container_width=True
        )

    else:

        st.info("No results available.")

# ==================================================
# STUDENT VIEW
# ==================================================

elif st.session_state.role == "Student":

    st.subheader("My Results")

    cur.execute("""
    SELECT
        R.RESULT_ID,
        E.EXAM_NAME,
        R.SCORE,
        R.TOTAL_MARKS,
        R.PERCENTAGE,
        R.STATUS

    FROM RESULTS R

    JOIN EXAMS E
        ON R.EXAM_ID = E.EXAM_ID

    WHERE R.STUDENT_ID=%s

    ORDER BY R.RESULT_ID DESC
    """, (st.session_state.user_id,))

    rows = cur.fetchall()

    if rows:

        st.dataframe(
            rows,
            use_container_width=True
        )

    else:

        st.info("No results found.")

# ==================================================
# SUMMARY
# ==================================================

st.markdown("---")

if st.session_state.role == "Student" and rows:

    total_exams = len(rows)
    passed = sum(1 for r in rows if r[5] == "PASS")
    failed = total_exams - passed

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Exams", total_exams)
    c2.metric("Passed", passed)
    c3.metric("Failed", failed)

# ==================================================
# BACK BUTTON
# ==================================================

st.markdown("---")

if st.button("⬅ Back to Dashboard", use_container_width=True):

    if st.session_state.role == "Teacher":
        st.switch_page("pages/teacher_dashboard.py")

    else:
        st.switch_page("pages/student_dashboard.py")

cur.close()
conn.close()