# MediSync 🏥
**A Full-Stack Healthcare Appointment Booking System**

![Python](https://img.shields.io/badge/Python-3.14-blue)
![Django](https://img.shields.io/badge/Django-6.0-green)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Cloud-blue)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple)

**[🔴 Live Demo: Click Here to View Project](https://medisync-app-n7l6.onrender.com/)**

## 📖 Overview
MediSync is a secure, dynamic web application designed to streamline hospital appointment scheduling. It features role-based authentication, allowing patients to register and book appointments with specific doctors, while hospital staff can manage departments and schedules via a dedicated admin portal.

## ✨ Key Features
* **Secure Authentication:** Custom patient registration and login system utilizing Django's built-in cryptographic hashing and session management.
* **Dynamic Booking Engine:** Real-time dropdowns populated directly from the relational database, ensuring patients only book active doctors and departments.
* **Relational Database Architecture:** Seamlessly connects standard User models with custom Patient, Doctor, and Appointment models.
* **Cloud Deployment:** Fully hosted on Render, utilizing PostgreSQL for production data and WhiteNoise for static file serving.
* **Responsive UI:** Clean, modern, mobile-first design built with Bootstrap 5.

## 🛠️ Tech Stack
* **Backend:** Python, Django
* **Frontend:** HTML5, CSS3, Bootstrap 5
* **Database:** PostgreSQL (Production), MySQL (Local Development)
* **Hosting/Deployment:** Render, Gunicorn, dj-database-url

## 🚀 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Veerendra-02/medisync.git
2. **Enter to folder:**
   ```bash
   cd medisync
3. **Create and activate virtual environment:**
   ```bash
   # Create the environment
   python -m venv venv

   # Activate on windows:
   venv\Scripts\Activate

   # Activate on macOS/Linux:
   source venv\bin\activate
4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
5. **Run database migrations:**
   ```bash
   python manage.py migrate
6. **Start the local development server:**
   ```bash
   python manage.py runserver
## 📬 Let's Connect
If you are a recruiter, hiring manager, or fellow developer, I would love to connect!
* **LinkedIn:** www.linkedin.com/in/boya-veerendra-ba707727b
* **Email:** boyaveerendra02@gmail.com
* **GitHub:** [@Veerendra-02](https://github.com/Veerendra-02)

## 📄 License
This project is open-source and available under the [MIT License](https://opensource.org/licenses/MIT).
