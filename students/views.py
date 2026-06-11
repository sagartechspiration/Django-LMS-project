from django.shortcuts import render
#from django.http import HttpResponse

'''
def student_home(request):
    return HttpResponse("Welcome to the Student Home Page!")
    '''
def student_home(request):
    return render(request, 'students/homepage.html')
