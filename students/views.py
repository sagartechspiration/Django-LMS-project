from django.shortcuts import redirect, render

from .forms import StudentForm
from .models import Student

def student_home(request):
    return render(request, 'students/homepage.html')

def student_profile(request):
    student = Student.objects.all()  # Fetch all students from the database
    return render(request, 'students/profile.html', {'student': student})

def student_courses(request):
    courses = ['python', 'django', 'javascript']
    return render(request, 'students/courses.html', {'courses': courses})
'''
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_profile')
        else:
            form = StudentForm() 
            # Create an instance of the form for a GET request

    return render(request, 'students/add_student.html', {'form': form})  
    # Render the form in the template
'''

def add_student(request):
    form = StudentForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect('student_profile')  # Redirect to the student profile page after successful submission

    return render(request, 'students/add_student.html', {'form': form})