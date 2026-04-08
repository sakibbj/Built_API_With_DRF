from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def Student(request):
    students = [
        {
            "id": 1,
            "name": "Sakib al hasan",
            "age": 25
        }
    ]
    return HttpResponse(students)