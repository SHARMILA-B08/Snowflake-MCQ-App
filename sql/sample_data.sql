USE DATABASE MCQ_SYSTEM;
USE SCHEMA APP_SCHEMA;

----------------------------------------------------
-- USERS
----------------------------------------------------

INSERT INTO USERS (NAME, EMAIL, PASSWORD, ROLE)
VALUES
('Teacher One','teacher@gmail.com','teacher123','Teacher'),
('Sharmila','sharmila@gmail.com','student123','Student'),
('Rahul','rahul@gmail.com','student123','Student'),
('Priya','priya@gmail.com','student123','Student'),
('Kavin','kavin@gmail.com','student123','Student');

----------------------------------------------------
-- QUESTIONS
----------------------------------------------------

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

('Python is a?',
'Programming Language',
'Database',
'Browser',
'Compiler',
'A',
20,
1),

('Which company developed Snowflake?',
'Google',
'Snowflake Inc',
'Microsoft',
'Amazon',
'B',
20,
1),

('Which keyword creates a function?',
'create',
'func',
'def',
'method',
'C',
20,
1),

('Which symbol is used for comments in Python?',
'//',
'#',
'/*',
'--',
'B',
20,
1),

('Which data type stores decimal values?',
'int',
'float',
'string',
'boolean',
'B',
20,
1),

('Which SQL statement inserts data?',
'INSERT',
'UPDATE',
'DELETE',
'ALTER',
'A',
20,
1),

('Which SQL clause sorts records?',
'GROUP BY',
'ORDER BY',
'HAVING',
'LIMIT',
'B',
20,
1),

('Snowflake is a?',
'Cloud Database',
'IDE',
'Browser',
'Language',
'A',
20,
1),

('Which keyword creates class in Python?',
'class',
'Class',
'define',
'object',
'A',
20,
1),

('HTML stands for?',
'Hyper Text Markup Language',
'Hyper Tool Markup Language',
'Home Text Markup Language',
'None',
'A',
20,
1);

----------------------------------------------------
-- EXAMS
----------------------------------------------------

INSERT INTO EXAMS
(
EXAM_NAME,
TOTAL_TIME,
CREATED_BY
)

VALUES

('Python Assessment',30,1),
('Snowflake Assessment',25,1);

----------------------------------------------------
-- EXAM QUESTIONS
----------------------------------------------------

INSERT INTO EXAM_QUESTIONS
(EXAM_ID,QUESTION_ID)

VALUES

(1,1),
(1,3),
(1,4),
(1,5),
(1,9),

(2,2),
(2,6),
(2,7),
(2,8),
(2,10);

----------------------------------------------------
-- ASSIGNED EXAMS
----------------------------------------------------

INSERT INTO ASSIGNED_EXAMS
(EXAM_ID,STUDENT_ID)

VALUES

(1,2),
(1,3),
(1,4),
(2,2),
(2,5);

----------------------------------------------------
-- RESULTS
----------------------------------------------------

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

(1,2,5,5,100,'PASS'),
(1,3,4,5,80,'PASS'),
(1,4,2,5,40,'FAIL'),
(2,2,5,5,100,'PASS');

----------------------------------------------------
-- CERTIFICATES
----------------------------------------------------

INSERT INTO CERTIFICATES
(
RESULT_ID,
CERTIFICATE_URL
)

VALUES

(1,'certificate_1.pdf'),
(2,'certificate_2.pdf'),
(4,'certificate_4.pdf');

----------------------------------------------------
-- EVALUATIONS
----------------------------------------------------

INSERT INTO EVALUATIONS
(
RESULT_ID,
FEEDBACK,
GRADE
)

VALUES

(1,'Excellent Performance','A+'),
(2,'Very Good','A'),
(3,'Need Improvement','C'),
(4,'Outstanding','A+');