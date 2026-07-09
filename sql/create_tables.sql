/*==========================================================
        SNOWFLAKE MCQ EXAMINATION SYSTEM
                CREATE TABLES
==========================================================*/

------------------------------------------------------------
-- CREATE DATABASE
------------------------------------------------------------

CREATE DATABASE IF NOT EXISTS MCQ_SYSTEM;

USE DATABASE MCQ_SYSTEM;

------------------------------------------------------------
-- CREATE SCHEMA
------------------------------------------------------------

CREATE SCHEMA IF NOT EXISTS APP_SCHEMA;

USE SCHEMA APP_SCHEMA;

------------------------------------------------------------
-- USERS TABLE
------------------------------------------------------------

CREATE OR REPLACE TABLE USERS
(
    USER_ID INT AUTOINCREMENT PRIMARY KEY,

    NAME STRING NOT NULL,

    EMAIL STRING UNIQUE NOT NULL,

    PASSWORD STRING NOT NULL,

    ROLE STRING NOT NULL,

    CREATED_AT TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
);

------------------------------------------------------------
-- QUESTIONS TABLE
------------------------------------------------------------

CREATE OR REPLACE TABLE QUESTIONS
(
    QUESTION_ID INT AUTOINCREMENT PRIMARY KEY,

    QUESTION_TEXT STRING NOT NULL,

    OPTION_A STRING NOT NULL,

    OPTION_B STRING NOT NULL,

    OPTION_C STRING NOT NULL,

    OPTION_D STRING NOT NULL,

    CORRECT_OPTION STRING NOT NULL,

    QUESTION_TIMER INT DEFAULT 15,

    CREATED_BY INT,

    CREATED_AT TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),

    FOREIGN KEY (CREATED_BY)
    REFERENCES USERS(USER_ID)
);

------------------------------------------------------------
-- EXAMS TABLE
------------------------------------------------------------

CREATE OR REPLACE TABLE EXAMS
(
    EXAM_ID INT AUTOINCREMENT PRIMARY KEY,

    EXAM_NAME STRING NOT NULL,

    TOTAL_TIME INT NOT NULL,

    CREATED_BY INT,

    CREATED_AT TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),

    FOREIGN KEY (CREATED_BY)
    REFERENCES USERS(USER_ID)
);

------------------------------------------------------------
-- EXAM QUESTIONS TABLE
------------------------------------------------------------

CREATE OR REPLACE TABLE EXAM_QUESTIONS
(
    ID INT AUTOINCREMENT PRIMARY KEY,

    EXAM_ID INT NOT NULL,

    QUESTION_ID INT NOT NULL,

    FOREIGN KEY (EXAM_ID)
    REFERENCES EXAMS(EXAM_ID),

    FOREIGN KEY (QUESTION_ID)
    REFERENCES QUESTIONS(QUESTION_ID)
);

------------------------------------------------------------
-- ASSIGNED EXAMS TABLE
------------------------------------------------------------

CREATE OR REPLACE TABLE ASSIGNED_EXAMS
(
    ASSIGN_ID INT AUTOINCREMENT PRIMARY KEY,

    EXAM_ID INT NOT NULL,

    STUDENT_ID INT NOT NULL,

    STATUS STRING DEFAULT 'Assigned',

    ASSIGNED_AT TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),

    FOREIGN KEY (EXAM_ID)
    REFERENCES EXAMS(EXAM_ID),

    FOREIGN KEY (STUDENT_ID)
    REFERENCES USERS(USER_ID)
);

------------------------------------------------------------
-- STUDENT ANSWERS TABLE
------------------------------------------------------------

CREATE OR REPLACE TABLE STUDENT_ANSWERS
(
    ANSWER_ID INT AUTOINCREMENT PRIMARY KEY,

    EXAM_ID INT NOT NULL,

    QUESTION_ID INT NOT NULL,

    STUDENT_ID INT NOT NULL,

    SELECTED_OPTION STRING,

    IS_CORRECT BOOLEAN,

    ANSWER_TIME TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),

    FOREIGN KEY (EXAM_ID)
    REFERENCES EXAMS(EXAM_ID),

    FOREIGN KEY (QUESTION_ID)
    REFERENCES QUESTIONS(QUESTION_ID),

    FOREIGN KEY (STUDENT_ID)
    REFERENCES USERS(USER_ID)
);

------------------------------------------------------------
-- RESULTS TABLE
------------------------------------------------------------

CREATE OR REPLACE TABLE RESULTS
(
    RESULT_ID INT AUTOINCREMENT PRIMARY KEY,

    EXAM_ID INT NOT NULL,

    STUDENT_ID INT NOT NULL,

    SCORE INT,

    TOTAL_MARKS INT,

    PERCENTAGE FLOAT,

    STATUS STRING,

    CREATED_AT TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),

    FOREIGN KEY (EXAM_ID)
    REFERENCES EXAMS(EXAM_ID),

    FOREIGN KEY (STUDENT_ID)
    REFERENCES USERS(USER_ID)
);

------------------------------------------------------------
-- CERTIFICATES TABLE
------------------------------------------------------------

CREATE OR REPLACE TABLE CERTIFICATES
(
    CERTIFICATE_ID INT AUTOINCREMENT PRIMARY KEY,

    RESULT_ID INT NOT NULL,

    CERTIFICATE_URL STRING,

    GENERATED_AT TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),

    FOREIGN KEY (RESULT_ID)
    REFERENCES RESULTS(RESULT_ID)
);

------------------------------------------------------------
-- EVALUATIONS TABLE
------------------------------------------------------------

CREATE OR REPLACE TABLE EVALUATIONS
(
    EVALUATION_ID INT AUTOINCREMENT PRIMARY KEY,

    RESULT_ID INT NOT NULL,

    FEEDBACK STRING,

    GRADE STRING,

    CREATED_AT TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),

    FOREIGN KEY (RESULT_ID)
    REFERENCES RESULTS(RESULT_ID)
);

------------------------------------------------------------
-- VERIFY TABLES
------------------------------------------------------------

SHOW TABLES;

------------------------------------------------------------
-- END OF SCRIPT
------------------------------------------------------------