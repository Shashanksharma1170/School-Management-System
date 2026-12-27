
# from django.urls import path
# from . import views

# urlpatterns = [
#     path(
#         'structures/',
#         views.fee_structure_list,
#         name='fee_structure_list'
#     ),

#     path('structures/create/', views.create_fee_structure, name='create_fee_structure'),
# ]


from django.urls import path
from . import views
from .views import fee_collection_report

urlpatterns = [
    path('structures/', views.fee_structure_list, name='fee_structure_list'),

    path('structures/create/', views.create_fee_structure, name='create_fee_structure'),

    path('assign/', views.assign_student_fee, name='assign_student_fee'),

    path('student-fees/', views.student_fee_list, name='student_fee_list'),

    # path('payments/record/', views.record_fee_payment, name='record_fee_payment'),
    path('payments/record/', views.record_fee_payment, name='record_fee_payment'),

    path('payments/history/', views.payment_history, name='payment_history'),

    path('receipt/<int:payment_id>/', views.fee_receipt, name='fee_receipt'),

    path('reports/collection/', views.fee_collection_report, name='fee_collection_report'),

]