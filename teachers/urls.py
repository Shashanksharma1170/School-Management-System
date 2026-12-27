from django.urls import path
from . import views

urlpatterns = [
    path('', views.teacher_list, name='teacher_list'),
    path('create/', views.teacher_create, name='teacher_create'),
    path(
    'edit/<int:pk>/',
    views.teacher_edit,
    name='teacher_edit'
),

path(
    '<int:pk>/',
    views.teacher_detail,
    name='teacher_detail'
),

path(
    '<int:pk>/deactivate/',
    views.teacher_deactivate,
    name='teacher_deactivate'
),
]