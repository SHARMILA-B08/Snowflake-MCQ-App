import streamlit as st
from database.connection import get_connection
from utils.css_loader import load_css

# ==================================================
# PAGE CONFIG
# ==================================================

st.set_page_config(
    page_title="Certificates",
    page_icon="🏆",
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

st.title("🏆 Certificates")
st.markdown("---")

# ==================================================
# TEACHER VIEW
# ==================================================

if st.session_state.role == "Teacher":

    st.subheader("Generated Certificates")

    cur.execute("""
    SELECT
        C.CERTIFICATE_ID,
        U.NAME,
        E.EXAM_NAME,
        R.PERCENTAGE,
        C.GENERATED_AT

    FROM CERTIFICATES C

    JOIN RESULTS R
    ON C.RESULT_ID = R.RESULT_ID

    JOIN USERS U
    ON R.STUDENT_ID = U.USER_ID

    JOIN EXAMS E
    ON R.EXAM_ID = E.EXAM_ID

    ORDER BY C.CERTIFICATE_ID DESC
    """)

    rows = cur.fetchall()

    if rows:

        st.dataframe(
            rows,
            use_container_width=True
        )

    else:

        st.info("No certificates generated.")

# ==================================================
# STUDENT VIEW
# ==================================================

else:

    st.subheader("My Certificates")

    cur.execute("""
    SELECT
        C.CERTIFICATE_ID,
        E.EXAM_NAME,
        R.PERCENTAGE,
        C.GENERATED_AT

    FROM CERTIFICATES C

    JOIN RESULTS R
    ON C.RESULT_ID = R.RESULT_ID

    JOIN EXAMS E
    ON R.EXAM_ID = E.EXAM_ID

    WHERE
        R.STUDENT_ID=%s
        AND
        R.STATUS='PASS'

    ORDER BY C.CERTIFICATE_ID DESC
    """, (st.session_state.user_id,))

    rows = cur.fetchall()

    if rows:

        for row in rows:

            with st.container():

                st.success("🎉 Congratulations!")

                st.write(f"**Certificate ID :** {row[0]}")
                st.write(f"**Exam :** {row[1]}")
                st.write(f"**Percentage :** {row[2]}%")
                st.write(f"**Generated On :** {row[3]}")

                st.download_button(
                    label="📄 Download Certificate",
                    data=f"""
SNOWFLAKE MCQ EXAMINATION SYSTEM

Certificate ID : {row[0]}

Student : {st.session_state.username}

Exam : {row[1]}

Percentage : {row[2]}%

Status : PASS

Congratulations on successfully completing the examination.
""",
                    file_name=f"Certificate_{row[0]}.txt",
                    mime="text/plain"
                )

                st.markdown("---")

    else:

        st.warning("No certificate available.")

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