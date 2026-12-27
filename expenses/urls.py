from django.urls import path
from . import views

urlpatterns = [
    path('', views.expense_list, name='expense_list'),
    path('create/', views.create_expense, name='create_expense'),
    path('reports/', views.expense_report, name='expense_report'),
    path('financial-dashboard/', views.financial_dashboard, name='financial_dashboard'),
    path('<int:expense_id>/edit/', views.edit_expense, name='edit_expense'),
path('<int:expense_id>/delete/', views.delete_expense, name='delete_expense'),
path('export/', views.export_expenses, name='export_expenses'),
]