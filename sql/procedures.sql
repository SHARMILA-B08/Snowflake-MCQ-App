USE DATABASE MCQ_SYSTEM;
USE SCHEMA APP_SCHEMA;

------------------------------------------------------------
-- 1. ADD STUDENT
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE ADD_STUDENT(
    P_NAME STRING,
    P_EMAIL STRING,
    P_PASSWORD STRING
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

INSERT INTO USERS
(
NAME,
EMAIL,
PASSWORD,
ROLE
)

VALUES
(
:P_NAME,
:P_EMAIL,
:P_PASSWORD,
'Student'
);

RETURN 'Student Added Successfully';

END;
$$;

------------------------------------------------------------
-- 2. ADD TEACHER
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE ADD_TEACHER(
    P_NAME STRING,
    P_EMAIL STRING,
    P_PASSWORD STRING
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

INSERT INTO USERS
(
NAME,
EMAIL,
PASSWORD,
ROLE
)

VALUES
(
:P_NAME,
:P_EMAIL,
:P_PASSWORD,
'Teacher'
);

RETURN 'Teacher Added Successfully';

END;
$$;

------------------------------------------------------------
-- 3. ADD QUESTION
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE ADD_QUESTION(
    P_QUESTION STRING,
    P_A STRING,
    P_B STRING,
    P_C STRING,
    P_D STRING,
    P_ANSWER STRING,
    P_TIMER INT,
    P_TEACHER INT
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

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
:P_QUESTION,
:P_A,
:P_B,
:P_C,
:P_D,
:P_ANSWER,
:P_TIMER,
:P_TEACHER
);

RETURN 'Question Added Successfully';

END;
$$;

------------------------------------------------------------
-- 4. CREATE EXAM
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE CREATE_EXAM(
    P_EXAM STRING,
    P_TIME INT,
    P_TEACHER INT
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

INSERT INTO EXAMS
(
EXAM_NAME,
TOTAL_TIME,
CREATED_BY
)

VALUES
(
:P_EXAM,
:P_TIME,
:P_TEACHER
);

RETURN 'Exam Created Successfully';

END;
$$;

------------------------------------------------------------
-- 5. ADD QUESTION TO EXAM
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE ADD_EXAM_QUESTION(
    P_EXAM INT,
    P_QUESTION INT
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

INSERT INTO EXAM_QUESTIONS
(
EXAM_ID,
QUESTION_ID
)

VALUES
(
:P_EXAM,
:P_QUESTION
);

RETURN 'Question Assigned To Exam';

END;
$$;

------------------------------------------------------------
-- 6. ASSIGN EXAM
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE ASSIGN_EXAM(
    P_EXAM INT,
    P_STUDENT INT
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

INSERT INTO ASSIGNED_EXAMS
(
EXAM_ID,
STUDENT_ID
)

VALUES
(
:P_EXAM,
:P_STUDENT
);

RETURN 'Exam Assigned Successfully';

END;
$$;

------------------------------------------------------------
-- 7. SAVE RESULT
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE SAVE_RESULT(
    P_EXAM INT,
    P_STUDENT INT,
    P_SCORE INT,
    P_TOTAL INT,
    P_PERCENT FLOAT,
    P_STATUS STRING
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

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
:P_EXAM,
:P_STUDENT,
:P_SCORE,
:P_TOTAL,
:P_PERCENT,
:P_STATUS
);

RETURN 'Result Saved Successfully';

END;
$$;

------------------------------------------------------------
-- 8. GENERATE CERTIFICATE
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE GENERATE_CERTIFICATE(
    P_RESULT INT,
    P_URL STRING
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

INSERT INTO CERTIFICATES
(
RESULT_ID,
CERTIFICATE_URL
)

VALUES
(
:P_RESULT,
:P_URL
);

RETURN 'Certificate Generated Successfully';

END;
$$;

------------------------------------------------------------
-- 9. ADD EVALUATION
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE ADD_EVALUATION(
    P_RESULT INT,
    P_FEEDBACK STRING,
    P_GRADE STRING
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

INSERT INTO EVALUATIONS
(
RESULT_ID,
FEEDBACK,
GRADE
)

VALUES
(
:P_RESULT,
:P_FEEDBACK,
:P_GRADE
);

RETURN 'Evaluation Added Successfully';

END;
$$;

------------------------------------------------------------
-- 10. UPDATE USER PROFILE
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE UPDATE_PROFILE(
    P_ID INT,
    P_NAME STRING,
    P_EMAIL STRING
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

UPDATE USERS

SET

NAME=:P_NAME,

EMAIL=:P_EMAIL

WHERE USER_ID=:P_ID;

RETURN 'Profile Updated Successfully';

END;
$$;

------------------------------------------------------------
-- 11. RESET PASSWORD
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE RESET_PASSWORD(
    P_EMAIL STRING,
    P_PASSWORD STRING
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

UPDATE USERS

SET PASSWORD=:P_PASSWORD

WHERE EMAIL=:P_EMAIL;

RETURN 'Password Reset Successfully';

END;
$$;

------------------------------------------------------------
-- 12. DELETE STUDENT
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE DELETE_STUDENT(
    P_ID INT
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

DELETE FROM USERS

WHERE USER_ID=:P_ID
AND ROLE='Student';

RETURN 'Student Deleted Successfully';

END;
$$;

------------------------------------------------------------
-- 13. DELETE QUESTION
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE DELETE_QUESTION(
    P_ID INT
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

DELETE FROM QUESTIONS

WHERE QUESTION_ID=:P_ID;

RETURN 'Question Deleted Successfully';

END;
$$;

------------------------------------------------------------
-- 14. DELETE EXAM
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE DELETE_EXAM(
    P_ID INT
)
RETURNS STRING
LANGUAGE SQL
AS
$$
BEGIN

DELETE FROM EXAM_QUESTIONS

WHERE EXAM_ID=:P_ID;

DELETE FROM ASSIGNED_EXAMS

WHERE EXAM_ID=:P_ID;

DELETE FROM EXAMS

WHERE EXAM_ID=:P_ID;

RETURN 'Exam Deleted Successfully';

END;
$$;

------------------------------------------------------------
-- 15. VIEW RESULTS
------------------------------------------------------------

CREATE OR REPLACE PROCEDURE VIEW_RESULTS()
RETURNS TABLE
(
    RESULT_ID INT,
    STUDENT_ID INT,
    EXAM_ID INT,
    SCORE INT,
    PERCENTAGE FLOAT,
    STATUS STRING
)
LANGUAGE SQL
AS
$$
DECLARE
    res RESULTSET DEFAULT (
        SELECT
            RESULT_ID,
            STUDENT_ID,
            EXAM_ID,
            SCORE,
            PERCENTAGE,
            STATUS
        FROM RESULTS
        ORDER BY RESULT_ID DESC
    );
BEGIN
    RETURN TABLE(res);
END;
$$;