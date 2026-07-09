import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css
from utils.session import logout

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Student Dashboard",
    page_icon="🎓",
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
# HEADER
# ==================================================

st.title("🎓 Student Dashboard")

st.success(f"Welcome, {st.session_state.username}")

st.markdown("---")

# ==================================================
# DATABASE
# ==================================================

conn = get_connection()
cur = conn.cursor()

student_id = st.session_state.user_id

# ==================================================
# COUNTS
# ==================================================

try:

    cur.execute("""
    SELECT COUNT(*)
    FROM ASSIGNED_EXAMS
    WHERE STUDENT_ID=%s
    """, (student_id,))
    assigned = cur.fetchone()[0]

    cur.execute("""
    SELECT COUNT(*)
    FROM RESULTS
    WHERE STUDENT_ID=%s
    """, (student_id,))
    results = cur.fetchone()[0]

    cur.execute("""
    SELECT COUNT(*)
    FROM CERTIFICATES C
    JOIN RESULTS R
    ON C.RESULT_ID = R.RESULT_ID
    WHERE R.STUDENT_ID=%s
    """, (student_id,))
    certificates = cur.fetchone()[0]

except:

    assigned = 0
    results = 0
    certificates = 0

# ==================================================
# METRICS
# ==================================================

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("📝 Assigned Exams", assigned)

with c2:
    st.metric("📊 Results", results)

with c3:
    st.metric("🏆 Certificates", certificates)

st.markdown("---")

# ==================================================
# QUICK ACTIONS
# ==================================================

st.subheader("🚀 Quick Actions")

col1, col2, col3 = st.columns(3)

with col1:

    if st.button("📝 Take Exam", use_container_width=True):
        st.switch_page("pages/take_exam.py")

with col2:

    if st.button("📊 View Results", use_container_width=True):
        st.switch_page("pages/results.py")

with col3:

    if st.button("🏆 Certificates", use_container_width=True):
        st.switch_page("pages/certificates.py")

st.markdown("---")

# ==================================================
# ASSIGNED EXAMS
# ==================================================

st.subheader("📚 Assigned Exams")

try:

    cur.execute("""
    SELECT
        A.ASSIGN_ID,
        E.EXAM_NAME,
        A.STATUS

    FROM ASSIGNED_EXAMS A

    JOIN EXAMS E
    ON A.EXAM_ID = E.EXAM_ID

    WHERE A.STUDENT_ID=%s

    ORDER BY A.ASSIGN_ID DESC
    """, (student_id,))

    rows = cur.fetchall()

    if rows:

        st.dataframe(
            rows,
            use_container_width=True
        )

    else:

        st.info("No Exams Assigned.")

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