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
```
<!doctype html>
<html lang="en">
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>CAMU Weekly Schedule</title>

    <!-- Bootstrap styles -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.9/dist/css/bootstrap.min.css"
          rel="stylesheet"
          integrity="sha384-yEPZ7jP9S0QKiUQ0m3jjsO4ProIW7wvR9gXkI7JOGa2XVsw53Yke2bsdkBbjmmiX"
          crossorigin="anonymous">
</head>
<body class="bg-light">

    <header class="bg-primary text-white text-center py-4">
        <h1 class="h2 mb-1">CAMU Weekly Schedule</h1>
        <p class="mb-0">Class timetable</p>
    </header>

    <main class="container my-5">
        <div class="card shadow-sm">
            <div class="card-body">
                <h2 class="h4 mb-3">Weekly Class Schedule</h2>

                <div class="table-responsive">
                    <table class="table table-bordered table-striped table-hover text-center align-middle">
                        <thead class="table-dark">
                            <tr>
                                <th scope="col">Day</th>
                                <th scope="col">9:00–10:00</th>
                                <th scope="col">10:00–11:00</th>
                                <th scope="col">11:00–12:00</th>
                                <th scope="col">1:00–2:00</th>
                            </tr>
                        </thead>
                        <tbody>
                            {% for row in schedule %}
                            <tr>
                                <th scope="row">{{ row.day }}</th>
                                {% for subject in row.periods %}
                                <td>{{ subject }}</td>
                                {% endfor %}
                            </tr>
                            {% endfor %}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    </main>

    <footer class="bg-dark text-white text-center py-3">
        <small>© 2026 CAMU Schedule</small>
    </footer>

</body>
</html>
```

## OUTPUT:
![alt text](image.png)

## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
