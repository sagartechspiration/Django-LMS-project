from django.urls import path
from . import views

urlpatterns = [
    path('', views.student_home, name='student_home'),
    path('profile/', views.student_profile, name='student_profile'),
    path('courses/', views.student_courses, name='student_courses'),
    path('add/', views.add_student, name='add_student'),
]