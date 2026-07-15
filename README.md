# 🔐 Face Recognition Login System

A secure authentication system built using **Django** and the **face_recognition** library that allows users to register and log in using facial recognition instead of traditional passwords. The project combines computer vision with a modern web interface to provide a fast, secure, and user-friendly authentication experience.

---

## 📖 Overview

The Face Recognition Login System is a web application that authenticates users by comparing their live facial image with the facial data stored during registration.

Instead of entering a username and password, users simply look at the camera to log in. The system captures the user's face, extracts facial encodings, compares them with the stored encodings, and grants access if a match is found.

---

## 🚀 Features

- User Registration
- Face Enrollment
- Face-Based Login
- Secure Authentication
- Live Webcam Capture
- Facial Encoding Storage
- Django Authentication Integration
- Responsive User Interface
- Fast Face Matching
- Easy-to-use Dashboard

---

## 🛠️ Technologies Used

### Backend
- Python 3.x
- Django
- face_recognition
- OpenCV
- NumPy
- SQLite3

### Frontend
- HTML5
- CSS3
- Bootstrap
- JavaScript

### Other Libraries
- dlib
- Pillow

---

## 📂 Project Structure

```
Face_Login/
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│
├── templates/
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│├── db.sqlite3
├── manage.py
└── requirements.txt
```

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/kirankr2345/Face-Recognition-Login.git
```

## 🧠 Face Recognition Workflow

```
User Face
      │
      ▼
Capture Image
      │
      ▼
Detect Face
      │
      ▼
Generate Face Encoding
      │
      ▼
Compare with Stored Encodings
      │
      ▼
Match Found?
   │         │
  Yes        No
   │         │
Login     Access Denied
```

---
## 👨‍💻 Author

**Kiran K R**

GitHub:
https://github.com/kriankr2345

---



