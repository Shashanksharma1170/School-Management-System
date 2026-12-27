
from django.urls import path
from . import views

urlpatterns = [

    path(
        'create/',
        views.create_notice,
        name='create_notice'
    ),

    path(
        'list/',
        views.notice_list,
        name='notice_list'
    ),

]
