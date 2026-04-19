# 💼 Employee Payroll Management System

A web-based Employee Payroll Management System built using **Python, Django, and MySQL**.
This application helps manage employee records and automate payroll calculations including bonuses, deductions, and net salary.

---

## 🚀 Features

* 🔐 User Authentication (Login & Logout)
* 👨‍💼 Add Employee Details
* 📋 View Employee List
* 💰 Generate Payroll
* 📊 View Payroll Records
* 🧮 Automatic Net Salary Calculation (with tax deduction)
* 🎨 Clean UI using Bootstrap

---

## 🛠️ Tech Stack

* **Backend:** Python, Django
* **Frontend:** HTML, Bootstrap
* **Database:** MySQL
* **Version Control:** Git & GitHub

---

## 📂 Project Structure

```
payroll_project/
project_root/
│
├── manage.py
│
├── payroll/                     # Django app
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   ├── tests.py
│      
│
├── payroll_project/            # Project configuration
│   ├── settings.py
│   ├── urls.py
│
├── templates/
│   ├── payroll/
│   │   ├── addEmp.html
│   │   ├── addPay.html
│   │   ├── base.html
│   │   ├── payroll_list.html
│   │   ├── signIn.html
│   │   ├── viewEmp.html
│   │
│   ├── registration/
│       ├── login.html
│
└── manage.py

```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/saturn56567878/Payroll.git
cd payroll-project
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv env
env\Scripts\activate   # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install django mysqlclient
```

### 4️⃣ Configure Database (MySQL)

Update `settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'payroll_db',
        'USER': 'root',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
    }
}
```

---

### 5️⃣ Run Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 6️⃣ Create Superuser

```bash
python manage.py createsuperuser
```

---

### 7️⃣ Run Server

```bash
python manage.py runserver
```

---

## 🔑 Default URLs

| Feature        | URL                |
| -------------- | ------------------ |
| Login          | `/accounts/login/` |
| Dashboard      | `/home/`           |
| Add Employee   | `/add/`            |
| View Employees | `/viewEmp/`        |
| Add Payroll    | `/addPay`          |
| View Payroll   | `/payroll/`        |

---

## 🧠 How It Works

* Employees are stored in the database.
* Payroll is linked to employees using a **ForeignKey**.
* Net salary is calculated using:

```python
net_salary = basic_salary + bonus - deductions - tax
```

## 🔥 Future Enhancements

* 📄 PDF Payslip Generation (ReportLab)
* 🔍 Search & Filter Employees
* ✏️ Update/Delete Records
* 📊 Dashboard Analytics

---
