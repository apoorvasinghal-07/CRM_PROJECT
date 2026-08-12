
# CRM Project

A web-based Customer Relationship Management (CRM) application developed using Python and Django. The project provides a dynamic platform for managing products, customer inquiries, applications, and website content through a user-friendly interface and Django Admin Panel.

## Features

* Dynamic Home Page
* Product Management
* Category and Subcategory Management
* Product Image Upload
* Contact Form with Database Storage
* Sign Up and Sign In Pages
* Online Application Form
* Education and Employment Details
* Skills and Qualifications
* Reference Information
* Blog Section
* Slider Management
* Django Admin Panel
* Database Integration
* Responsive User Interface

## Technologies Used

* Python
* Django
* HTML5
* CSS3
* Bootstrap
* SQLite / Database
* Django Template Language
* Git
* GitHub

## Project Structure

```text
CRM_Project/
│
├── application/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── product/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   └── views.py
│
├── templates/
│   ├── cms/
│   │   ├── header.html
│   │   └── footer.html
│   ├── application.html
│   ├── product.html
│   ├── contact.html
│   ├── signin.html
│   └── signup.html
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── manage.py
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### 2. Navigate to the Project Directory

```bash
cd CRM_Project
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Create a Superuser

```bash
python manage.py createsuperuser
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open the following URL in your browser:

```text
http://127.0.0.1:8000/
```

Django Admin Panel:

```text
http://127.0.0.1:8000/admin/
```

## Database and Admin Panel

The project uses Django ORM for database operations. Models are registered with the Django Admin Panel, allowing authorized users to manage products, applications, contact submissions, and other website data.

## Application Module

The project includes a dedicated Application module where users can submit:

* Personal Information
* Education Details
* Employment History
* Skills and Qualifications
* Reference Details
* Applicant Signature

Submitted application data can be managed through the Django Admin Panel.

## Project Architecture

The application follows Django's MTV architecture:

* Model: Handles database structure and data
* Template: Handles the user interface
* View: Handles application logic and requests

The basic data flow is:

```text
User
  |
  v
Django Website
  |
  v
URLs and Views
  |
  v
Django ORM
  |
  v
Database
  |
  v
Django Admin Panel
```

## Project Objective

The objective of this project is to develop a practical Django-based web application demonstrating backend development, database management, form handling, CRUD operations, admin panel customization, URL routing, template integration, and dynamic content rendering.

## Future Improvements

* REST API integration using Django REST Framework
* User authentication and authorization
* Advanced search and filtering
* Enhanced form validation
* Production deployment
* Frontend and backend API integration

## Developer

Apoorva Singhal

B.Tech CSE (AI & ML)
