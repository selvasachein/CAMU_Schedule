# Ex08 CAMU Schedule using Bootstrap
## Date:

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :

## CMD COMMANDS

pip install django
django-admin startproject myproject
cd myproject
python manage.py startapp schedule

## settings.py

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'schedule',
]

## models.py

from django.db import models

class Timetable(models.Model):
    day = models.CharField(max_length=20)
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.day

## admin.py

from django.contrib import admin
from .models import Timetable

admin.site.register(Timetable)

## urls.py

schedule/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('', views.slot, name='slot'),
]

myproject/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('schedule.urls')),
]

html code

<!DOCTYPE html>
<html>
<head>
    <title>CAMU Schedule</title>

    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">

    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">

    <style>
        body {
            background-color: #f5f5f5;
        }

        h2 {
            text-align: center;
            margin: 30px;
            font-family: Georgia;
        }

        th {
            background-color: #d6cf9c !important;
        }

        td, th {
            text-align: center;
            vertical-align: middle;
            padding: 15px !important;
        }

        .free {
            background-color: #dcecf0 !important;
        }

        .subject {
            background-color: #dce2f0 !important;
        }

        .mentor {
            background-color: #dce8b5 !important;
        }
    </style>
</head>

<body>

<div class="container-fluid mt-4">

    <h2>Semester Timetable</h2>

    <div class="table-responsive">

        <table class="table table-bordered table-striped table-hover">

            <thead>
                <tr>
                    <th>Day / Time</th>
                    <th>8:00 - 9:30</th>
                    <th>9:45 - 11:15</th>
                    <th>11:30 - 12:15</th>
                    <th>12:15 - 1:00</th>
                    <th>1:15 - 2:45</th>
                    <th>3:00 - 4:30</th>
                </tr>
            </thead>

            <tbody>

                <tr>
                    <th>Monday</th>
                    <td class="free">FREE SLOT</td>
                    <td class="subject">Python Programming</td>
                    <td class="subject">Python Programming</td>
                    <td class="mentor">Mentor Meet</td>
                    <td class="free">FREE SLOT</td>
                    <td class="free">FREE SLOT</td>
                </tr>

                <tr>
                    <th>Tuesday</th>
                    <td class="subject">Engineering Design and Modelling</td>
                    <td class="subject">Engineering Design and Modelling</td>
                    <td class="subject">Engineering Design and Modelling</td>
                    <td class="mentor">Mentor Meet</td>
                    <td class="subject">Fundamentals of Web Application Development</td>
                    <td class="subject">Python Programming</td>
                </tr>

                <tr>
                    <th>Wednesday</th>
                    <td class="free">FREE SLOT</td>
                    <td class="free">FREE SLOT</td>
                    <td class="mentor">Mentor Meet</td>
                    <td class="free">FREE SLOT</td>
                    <td class="free">FREE SLOT</td>
                    <td class="subject">Fundamentals of Web Application Development</td>
                </tr>

                <tr>
                    <th>Thursday</th>
                    <td class="subject">Python Programming</td>
                    <td class="subject">Python Programming</td>
                    <td class="free">FREE SLOT</td>
                    <td class="mentor">Mentor Meet</td>
                    <td class="subject">Fundamentals of Web Application Development</td>
                    <td class="subject">Basic Electrical, Electronics and Measurement Engineering</td>
                </tr>

                <tr>
                    <th>Friday</th>
                    <td class="subject">Computer Architecture</td>
                    <td class="subject">Computer Architecture</td>
                    <td class="mentor">Mentor Meet</td>
                    <td class="free">FREE SLOT</td>
                    <td class="free">FREE SLOT</td>
                    <td class="free">FREE SLOT</td>
                </tr>

                <tr>
                    <th>Saturday</th>
                    <td class="subject">Engineering Mechanics and Product Development</td>
                    <td class="subject">Engineering Mechanics and Product Development</td>
                    <td class="free">FREE SLOT</td>
                    <td class="free">FREE SLOT</td>
                    <td class="subject">Computer Architecture</td>
                    <td class="free">FREE SLOT</td>
                </tr>

            </tbody>

        </table>

    </div>

    <footer class="text-center mt-4">
        <p>&copy; 2026 CAMU Schedule. All Rights Reserved.</p>
    </footer>

</div>

</body>
</html>

## run the project

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver

Open Chrome:
Timetable: http://127.0.0.1:8000/
Django Admin: http://127.0.0.1:8000/admin/


## OUTPUT:

<img width="1910" height="812" alt="image" src="https://github.com/user-attachments/assets/f0e55067-9b8a-477d-98d6-48741ceb2c90" />





## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
