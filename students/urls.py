from django.urls import path
from students.views import student_admission,student_list,student_detail,student_edit,student_parent_create,parent_list,parent_create,student_parent_list,parent_dashboard

urlpatterns = [
    path(
        'admission/',
        student_admission,
        name='student_admission'
    ),
]
urlpatterns = [
    path(
        'admission/',
        student_admission,
        name='student_admission'
    ),

    path(
        'list/',
        student_list,
        name='student_list'
    ),


    path(
    'detail/<int:pk>/',
    student_detail,
    name='student_detail'
),


path(
    'edit/<int:pk>/',
    student_edit,
    name='student_edit'
),


path(
    'parents/',
    parent_list,
    name='parent_list'
),

path(
    'parents/create/',
    parent_create,
    name='parent_create'
),

path(
    'student-parents/',
    student_parent_list,
    name='student_parent_list'
),

path(
    'student-parents/create/',
    student_parent_create,
    name='student_parent_create'
),

path(
    'parent-dashboard/',
    parent_dashboard,
    name='parent_dashboard'
),
]