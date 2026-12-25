# SnapClass – AI-Powered Smart Attendance System

SnapClass is an AI-powered attendance management system designed to simplify and automate student attendance using face recognition and voice recognition technologies.

## Features

- Teacher registration and login
- Student registration
- Face recognition-based attendance
- Voice recognition-based attendance
- Subject and class management
- Student enrollment using subject codes
- Attendance records and tracking
- Supabase database integration
- Streamlit-based user interface

## Technologies Used

- **Programming Language:** Python
- **Frontend:** Streamlit
- **Database:** Supabase
- **Face Recognition:** Dlib, Scikit-learn
- **Voice Recognition:** Resemblyzer, Librosa
- **Data Processing:** NumPy, Pandas
- **Security:** Bcrypt

## Project Structure

```text
SnapClass/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .streamlit/
└── src/
    ├── components/
    ├── database/
    ├── pipelines/
    ├── screens/
    └── ui/
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd SnapClass
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows:

```powershell
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Supabase secrets

Create `.streamlit/secrets.toml`:

```toml
SUPABASE_URL = "YOUR_SUPABASE_URL"
SUPABASE_KEY = "YOUR_SUPABASE_KEY"
```

Never upload actual credentials to GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

## Database

SnapClass uses Supabase as its backend database for storing teacher accounts, student records, subjects, enrollments and attendance logs.

## Project Purpose

This project is developed for academic purposes to explore the practical application of Artificial Intelligence, Machine Learning, biometric recognition and cloud-based database technologies in educational institutions.

## Disclaimer

This is an academic project and has not been validated as a production-grade biometric attendance system.