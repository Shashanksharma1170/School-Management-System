
from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_homework, name='create_homework'),
    path('list/', views.homework_list, name='homework_list'),


    path(
    'student/list/',
    views.student_homework_list,
    name='student_homework_list'
),

path(
    'student/submit/<int:homework_id>/',
    views.submit_homework,
    name='submit_homework'
),

path(
    'teacher/submissions/',
    views.teacher_homework_submissions,
    name='teacher_homework_submissions'
),


path(
    'teacher/check/<int:submission_id>/',
    views.check_homework_submission,
    name='check_homework_submission'
),

path(
    'student/results/',
    views.student_homework_results,
    name='student_homework_results'
),
]
