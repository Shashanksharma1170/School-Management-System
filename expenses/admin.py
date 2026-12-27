from django.contrib import admin
from .models import Expense


@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'category',
        'amount',
        'expense_date',
        'vendor_name',
        'payment_method',
        'payment_status',
    )

    list_filter = (
        'category',
        'payment_status',
        'payment_method',
        'expense_date',
    )

    search_fields = (
        'title',
        'vendor_name',
        'invoice_number',
    )

    ordering = ('-expense_date',)

    readonly_fields = (
        'created_at',
        'updated_at',
    )