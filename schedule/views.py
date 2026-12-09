from django.shortcuts import render

# Create your views here.

def home(request):
    schedule = [
        {
            "day": "Monday",
            "periods": ["Mathematics", "Physics", "English", "Computer Science"],
        },
        {
            "day": "Tuesday",
            "periods": ["Chemistry", "Mathematics", "Computer Science", "English"],
        },
        {
            "day": "Wednesday",
            "periods": ["Physics", "English", "Mathematics", "Chemistry"],
        },
        {
            "day": "Thursday",
            "periods": ["Computer Science", "Chemistry", "Physics", "Mathematics"],
        },
        {
            "day": "Friday",
            "periods": ["English", "Computer Science", "Chemistry", "Physics"],
        },
    ]

    return render(request, "schedule/home.html", {"schedule": schedule})