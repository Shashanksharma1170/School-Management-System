# from django.urls import path
# from . import views

# urlpatterns = [

#     # Parent URLs
#     path('book/', views.book_meeting, name='book_meeting'),

#     path('my-meetings/', views.my_meetings, name='my_meetings'),

#     path(
#         'cancel/<int:meeting_id>/',
#         views.cancel_meeting,
#         name='cancel_meeting'
#     ),

#     # Teacher URLs
#     path(
#         'teacher-meetings/',
#         views.teacher_meetings,
#         name='teacher_meetings'
#     ),

#     path(
#         'approve/<int:meeting_id>/',
#         views.approve_meeting,
#         name='approve_meeting'
#     ),

#     path(
#         'reject/<int:meeting_id>/',
#         views.reject_meeting,
#         name='reject_meeting'
#     ),

#     # Admin URLs
#     path(
#         'all-meetings/',
#         views.all_meetings,
#         name='all_meetings'
#     ),

# ]







from django.urls import path
from . import views

urlpatterns = [
    path('book/', views.book_meeting, name='book_meeting'),
    path('my-meetings/', views.my_meetings, name='my_meetings'),
    path('cancel/<int:meeting_id>/', views.cancel_meeting, name='cancel_meeting'),

    path('teacher-meetings/', views.teacher_meetings, name='teacher_meetings'),
    path('approve/<int:meeting_id>/', views.approve_meeting, name='approve_meeting'),
    path('reject/<int:meeting_id>/', views.reject_meeting, name='reject_meeting'),

    path(
        'reschedule/<int:meeting_id>/',
        views.reschedule_meeting,
        name='reschedule_meeting'
    ),

    path(
        'complete/<int:meeting_id>/',
        views.complete_meeting,
        name='complete_meeting'
    ),

    path('all-meetings/', views.all_meetings, name='all_meetings'),
]
