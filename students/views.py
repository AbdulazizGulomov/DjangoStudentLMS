from django.shortcuts import render, redirect
from .models import Student

def home(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")

        # Save student
        Student.objects.create(name=name, age=age)

        return redirect('home')  # reload the same page

    # show all students under the form
    students = Student.objects.all()

    return render(request, 'home.html', {'students': students})
