from django.http import HttpResponse
from datetime import datetime

def home(request):
    return HttpResponse("Welcome to Django")

def about(request):
    return HttpResponse("Welcome to about page.")

def square(request, num):
    result = num * num
    return HttpResponse(f"Square of {num} is {result}")

def sum(request, a, b):
    result = a + b
    return HttpResponse(f"The sum of {a} and {b} is {result}")

def evenodd(request, number):
    if number%2==0:
        return HttpResponse(f"{number} is an even number")
    else:
        return HttpResponse(f"{number} is odd number")
    
def student(request):
    return HttpResponse(
        """
        <h2>Student Information </h2>
        <p>Name: Rahul</p>
        <p>Roll: 101</p>
        <p>Course: B.tech CSE</p>
"""
    )

def names(request, name):
    return HttpResponse(f"Hello, {name}!")

def current_time(request):
    now = datetime.now()
    return HttpResponse(f"current Date and Time: {now}")

def check_age(request, age):
    if age>= 18:
        return HttpResponse("Eligible for voting")
    else:
        return HttpResponse("Not Eligible for voting")
    

