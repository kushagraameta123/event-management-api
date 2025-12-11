\# Event Management System API\
\
This repository contains my submission for the Event Management System
assignment. It is a backend API built with Django and Django REST
Framework (DRF) designed to handle event creation, user RSVPs, and
reviews in a secure and scalable way.\
\
\## Project Overview\
\
The goal of this project was to build a robust REST API that mimics
real-world event platforms. I focused on clean architecture, separation
of concerns, and security.\
\
\### Key Features\
- Secure Authentication: Implemented JWT (JSON Web Tokens) to handle
stateless and secure user authentication.\
- Event Management: Full CRUD (Create, Read, Update, Delete)
functionality. Users can create public or private events.\
- Custom Permissions: I wrote custom permission classes to ensure data
integrity, for example, only the original organizer can edit or delete
their event.\
- RSVP System: A dedicated endpoint allows users to set their status
(Going, Maybe, Not Going) without duplicate entries.\
- Reviews and Ratings: Users can leave ratings (1-5) and comments on
events they attended.\
- Search and Filtering: Events can be easily filtered by title,
location, or organizer name.\
\
\## Tech Stack\
\
- Language: Python 3.10+\
- Framework: Django 5.x\
- API Toolkit: Django REST Framework\
- Authentication: SimpleJWT\
- Database: SQLite (Default for development)\
\
\## Setup Instructions\
\
Follow these steps to get the API running on your local machine:\
\
1. Clone the repository:\
git clone \<YOUR_GITHUB_REPO_LINK_HERE\>\
cd event_manager\
\
2. Create and Activate Virtual Environment:\
python -m venv venv\
source venv/bin/activate\
\
3. Install Dependencies:\
pip install -r requirements.txt\
\
4. Database Setup:\
python manage.py makemigrations\
python manage.py migrate\
\
5. Create Admin User:\
python manage.py createsuperuser\
\
6. Run the Server:\
python manage.py runserver\
\
You can now access the API at http://127.0.0.1:8000/api/events/\
\
\## Testing\
\
I have included unit tests to verify the core logic. You can run them
with:\
python manage.py test api\
\
---\
Submitted by Kushagra Ameta
