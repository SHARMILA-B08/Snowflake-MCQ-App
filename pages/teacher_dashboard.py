import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css
from utils.session import logout

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Teacher Dashboard",
    page_icon="👨‍🏫",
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
# HEADER
# ==================================================

st.title("👨‍🏫 Teacher Dashboard")
st.success(f"Welcome, {st.session_state.username}")

st.markdown("---")

# ==================================================
# DATABASE CONNECTION
# ==================================================

conn = get_connection()
cur = conn.cursor()

# ==================================================
# COUNTS
# ==================================================

cur.execute("SELECT COUNT(*) FROM USERS WHERE ROLE='Student'")
students = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM QUESTIONS")
questions = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM EXAMS")
exams = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM RESULTS")
results = cur.fetchone()[0]

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("👨‍🎓 Students", students)

with c2:
    st.metric("❓ Questions", questions)

with c3:
    st.metric("📝 Exams", exams)

with c4:
    st.metric("📊 Results", results)

st.markdown("---")

# ==================================================
# QUICK ACTIONS
# ==================================================

st.subheader("🚀 Quick Actions")

col1, col2, col3 = st.columns(3)

with col1:

    if st.button("👨‍🎓 Manage Students", use_container_width=True):
        st.switch_page("pages/manage_students.py")

    if st.button("❓ Manage Questions", use_container_width=True):
        st.switch_page("pages/manage_questions.py")

with col2:

    if st.button("📝 Manage Exams", use_container_width=True):
        st.switch_page("pages/manage_exams.py")

    if st.button("📨 Assign Exams", use_container_width=True):
        st.switch_page("pages/assign_exam.py")

with col3:

    if st.button("📊 View Results", use_container_width=True):
        st.switch_page("pages/results.py")

    if st.button("🏆 Certificates", use_container_width=True):
        st.switch_page("pages/certificates.py")

st.markdown("---")

# ==================================================
# RECENT RESULTS
# ==================================================

st.subheader("📋 Recent Results")

try:

    cur.execute("""
    SELECT
        RESULT_ID,
        STUDENT_ID,
        SCORE,
        PERCENTAGE,
        STATUS
    FROM RESULTS
    ORDER BY RESULT_ID DESC
    LIMIT 10
    """)

    rows = cur.fetchall()

    if rows:

        st.dataframe(
            rows,
            use_container_width=True
        )

    else:

        st.info("No Results Available")

except Exception as e:

    st.error(e)

st.markdown("---")

# ==================================================
# LOGOUT
# ==================================================

if st.button("🚪 Logout", use_container_width=True):

    logout()

    st.switch_page("app.py")

cur.close()
conn.close()