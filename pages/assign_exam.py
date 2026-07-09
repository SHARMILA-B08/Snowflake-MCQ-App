import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Assign Exams",
    page_icon="📨",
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

st.title("📨 Assign Exams")
st.markdown("---")

# ==================================================
# LOAD EXAMS
# ==================================================

cur.execute("""
SELECT EXAM_ID, EXAM_NAME
FROM EXAMS
ORDER BY EXAM_NAME
""")

exam_rows = cur.fetchall()

if not exam_rows:
    st.warning("No exams available.")
    st.stop()

exam_dict = {
    row[1]: row[0]
    for row in exam_rows
}

# ==================================================
# LOAD STUDENTS
# ==================================================

cur.execute("""
SELECT USER_ID, NAME
FROM USERS
WHERE ROLE='Student'
ORDER BY NAME
""")

student_rows = cur.fetchall()

if not student_rows:
    st.warning("No students available.")
    st.stop()

student_dict = {
    row[1]: row[0]
    for row in student_rows
}

# ==================================================
# ASSIGN EXAM
# ==================================================

st.subheader("➕ Assign Exam")

selected_exam = st.selectbox(
    "Select Exam",
    list(exam_dict.keys())
)

selected_students = st.multiselect(
    "Select Students",
    list(student_dict.keys())
)

if st.button("Assign Exam", use_container_width=True):

    exam_id = exam_dict[selected_exam]
    count = 0

    for student in selected_students:

        student_id = student_dict[student]

        cur.execute("""
        SELECT COUNT(*)
        FROM ASSIGNED_EXAMS
        WHERE EXAM_ID=%s
        AND STUDENT_ID=%s
        """, (exam_id, student_id))

        exists = cur.fetchone()[0]

        if exists == 0:

            cur.execute("""
            INSERT INTO ASSIGNED_EXAMS
            (
                EXAM_ID,
                STUDENT_ID
            )
            VALUES
            (
                %s,%s
            )
            """, (exam_id, student_id))

            count += 1

    conn.commit()

    st.success(f"✅ {count} student(s) assigned successfully.")

    st.rerun()

# ==================================================
# VIEW ASSIGNMENTS
# ==================================================

st.markdown("---")
st.subheader("📋 Assigned Exams")

cur.execute("""
SELECT
A.ASSIGN_ID,
U.NAME,
E.EXAM_NAME,
A.STATUS

FROM ASSIGNED_EXAMS A

JOIN USERS U
ON A.STUDENT_ID = U.USER_ID

JOIN EXAMS E
ON A.EXAM_ID = E.EXAM_ID

ORDER BY A.ASSIGN_ID DESC
""")

assignments = cur.fetchall()

if assignments:

    st.dataframe(
        assignments,
        use_container_width=True
    )

else:

    st.info("No assignments available.")

# ==================================================
# DELETE ASSIGNMENT
# ==================================================

st.markdown("---")
st.subheader("🗑 Delete Assignment")

assign_id = st.number_input(
    "Assignment ID",
    min_value=1,
    step=1
)

if st.button("Delete Assignment", use_container_width=True):

    cur.execute("""
    DELETE FROM ASSIGNED_EXAMS
    WHERE ASSIGN_ID=%s
    """, (assign_id,))

    conn.commit()

    st.success("Assignment deleted successfully.")

    st.rerun()

# ==================================================
# BACK BUTTON
# ==================================================

st.markdown("---")

if st.button("⬅ Back to Dashboard", use_container_width=True):
    st.switch_page("pages/teacher_dashboard.py")

cur.close()
conn.close()