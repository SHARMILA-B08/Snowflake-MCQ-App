import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Evaluation",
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

st.title("📝 Student Evaluation")
st.markdown("---")

# ==================================================
# LOAD RESULTS
# ==================================================

cur.execute("""
SELECT
R.RESULT_ID,
U.NAME,
E.EXAM_NAME,
R.PERCENTAGE,
R.STATUS

FROM RESULTS R

JOIN USERS U
ON R.STUDENT_ID=U.USER_ID

JOIN EXAMS E
ON R.EXAM_ID=E.EXAM_ID

ORDER BY R.RESULT_ID DESC
""")

results = cur.fetchall()

if len(results) == 0:

    st.info("No Results Available")

else:

    st.subheader("📊 Results")

    st.dataframe(
        results,
        use_container_width=True
    )

st.markdown("---")

# ==================================================
# ADD EVALUATION
# ==================================================

st.subheader("➕ Add Evaluation")

result_id = st.number_input(
    "Result ID",
    min_value=1,
    step=1
)

feedback = st.text_area(
    "Feedback"
)

grade = st.selectbox(
    "Grade",
    ["A+", "A", "B+", "B", "C", "Fail"]
)

if st.button(
    "Save Evaluation",
    use_container_width=True
):

    cur.execute("""
    INSERT INTO EVALUATIONS
    (
        RESULT_ID,
        FEEDBACK,
        GRADE
    )
    VALUES
    (
        %s,%s,%s
    )
    """,
    (
        result_id,
        feedback,
        grade
    ))

    conn.commit()

    st.success("Evaluation Saved Successfully")

    st.rerun()

# ==================================================
# VIEW EVALUATIONS
# ==================================================

st.markdown("---")

st.subheader("📋 Evaluation List")

cur.execute("""
SELECT
EVALUATION_ID,
RESULT_ID,
FEEDBACK,
GRADE
FROM EVALUATIONS
ORDER BY EVALUATION_ID DESC
""")

rows = cur.fetchall()

if rows:

    st.dataframe(
        rows,
        use_container_width=True
    )

else:

    st.info("No Evaluations Found")

# ==================================================
# UPDATE EVALUATION
# ==================================================

st.markdown("---")

st.subheader("✏ Update Evaluation")

evaluation_id = st.number_input(
    "Evaluation ID",
    min_value=1,
    key="update"
)

new_feedback = st.text_area(
    "New Feedback"
)

new_grade = st.selectbox(
    "New Grade",
    ["A+", "A", "B+", "B", "C", "Fail"],
    key="grade_update"
)

if st.button(
    "Update Evaluation",
    use_container_width=True
):

    cur.execute("""
    UPDATE EVALUATIONS
    SET
        FEEDBACK=%s,
        GRADE=%s
    WHERE EVALUATION_ID=%s
    """,
    (
        new_feedback,
        new_grade,
        evaluation_id
    ))

    conn.commit()

    st.success("Evaluation Updated Successfully")

    st.rerun()

# ==================================================
# DELETE EVALUATION
# ==================================================

st.markdown("---")

st.subheader("🗑 Delete Evaluation")

delete_id = st.number_input(
    "Evaluation ID to Delete",
    min_value=1,
    key="delete"
)

if st.button(
    "Delete Evaluation",
    use_container_width=True
):

    cur.execute("""
    DELETE FROM EVALUATIONS
    WHERE EVALUATION_ID=%s
    """,
    (delete_id,)
    )

    conn.commit()

    st.success("Evaluation Deleted Successfully")

    st.rerun()

# ==================================================
# BACK BUTTON
# ==================================================

st.markdown("---")

if st.button(
    "⬅ Back to Dashboard",
    use_container_width=True
):

    st.switch_page(
        "pages/teacher_dashboard.py"
    )

cur.close()
conn.close()