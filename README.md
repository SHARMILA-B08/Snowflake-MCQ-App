# 🎓 Snowflake MCQ Examination System

A professional Online MCQ Examination System developed using **Python, Streamlit, and Snowflake**. This application enables teachers to manage online examinations and students to attend exams, view results, and download certificates.

---

# 📌 Project Overview

The Snowflake MCQ Examination System is a cloud-based examination platform that allows teachers to create questions, create exams, assign exams to students, evaluate results, and generate certificates.

Students can securely log in, take assigned exams, view their scores, and access certificates after successfully passing the examination.

---

# 🚀 Features

## 👨‍🏫 Teacher

- Teacher Login
- Manage Students
- Manage Questions
- Create Exams
- Assign Exams
- Evaluate Students
- View Results
- Generate Certificates
- Profile Management

---

## 👨‍🎓 Student

- Student Login
- View Assigned Exams
- Take Online Exam
- Automatic Score Calculation
- View Results
- Download Certificate
- Profile Management
- Forgot Password

---

# 🛠 Technology Stack

| Technology | Purpose |
|------------|---------|
| Python | Backend |
| Streamlit | User Interface |
| Snowflake | Cloud Database |
| SQL | Database Queries |
| Bcrypt | Password Hashing |
| CSS | UI Styling |
| Python Dotenv | Environment Variables |

---

# 📂 Project Structure

```
Snowflake-MCQ-App
│
├── app.py
├── requirements.txt
├── README.md
├── .env
│
├── assets
│   └── style.css
│
├── auth
│   └── login.py
│
├── database
│   └── connection.py
│
├── utils
│   ├── auth.py
│   ├── css_loader.py
│   └── session.py
│
├── pages
│   ├── register.py
│   ├── forgot_password.py
│   ├── teacher_dashboard.py
│   ├── student_dashboard.py
│   ├── manage_students.py
│   ├── manage_questions.py
│   ├── manage_exams.py
│   ├── assign_exam.py
│   ├── take_exam.py
│   ├── results.py
│   ├── certificate.py
│   ├── evaluation.py
│   └── profile.py
│
└── sql
    └── database.sql
```

---

# ⚙️ Installation

## Clone the Project

```bash
git clone <repository_url>
```

---

## Open Project

```bash
cd Snowflake-MCQ-App
```

---

## Install Requirements

```bash
pip install -r requirements.txt
```

---

## Configure Environment Variables

Create a **.env** file and add your Snowflake credentials.

```env
SNOWFLAKE_USER=SHARMZ
SNOWFLAKE_PASSWORD=Sharmilazb@270806
SNOWFLAKE_ACCOUNT=blufzlc-cy46010
SNOWFLAKE_WAREHOUSE=COMPUTE_WH
SNOWFLAKE_DATABASE=EXAM_DB
SNOWFLAKE_SCHEMA=EXAM_SCHEMA
SNOWFLAKE_ROLE=ACCOUNTADMIN
```

---

## Run the Application

```bash
streamlit run app.py
```

---

# 🗄 Database

The application uses the following tables:

- USERS
- QUESTIONS
- EXAMS
- EXAM_QUESTIONS
- ASSIGNED_EXAMS
- STUDENT_ANSWERS
- RESULTS
- CERTIFICATES
- EVALUATIONS

---

# 🔐 Security Features

- Password Hashing using Bcrypt
- Role-Based Authentication
- Session Management
- Protected Pages
- Snowflake Cloud Database

---

# 📸 Application Modules

- Login
- Registration
- Forgot Password
- Teacher Dashboard
- Student Dashboard
- Student Management
- Question Management
- Exam Management
- Assign Exams
- Take Exam
- Results
- Certificate
- Evaluation
- Profile

---

# 🎯 Future Enhancements

- Email Notifications
- OTP Verification
- AI-Based Proctoring
- Webcam Monitoring
- Timer-Based Auto Submission
- PDF Certificate Generation
- Analytics Dashboard
- Dark Mode
- Mobile Responsive UI

---

# 👩‍💻 Developed By

**Sharmila B**

B.Tech Information Technology

Kingston Engineering College

---

# 📄 License

This project is developed for educational purposes.