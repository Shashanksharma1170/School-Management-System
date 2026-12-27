
from django.contrib import admin
from .models import FeeStructure, StudentFee, FeePayment


@admin.register(FeeStructure)
class FeeStructureAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'academic_year',
        'school_class',
        'amount',
        'due_date',
    )

    list_filter = (
        'academic_year',
        'school_class',
    )

    search_fields = (
        'name',
        'school_class__name',
    )


@admin.register(StudentFee)
class StudentFeeAdmin(admin.ModelAdmin):

    list_display = (
        'enrollment',
        'fee_structure',
        'total_amount',
        'paid_amount',
        'balance_amount',
        'payment_status',
    )

    list_filter = (
        'fee_structure',
        'fee_structure__academic_year',
        'fee_structure__school_class',
    )

    search_fields = (
        'enrollment__student__first_name',
        'enrollment__student__last_name',
        'enrollment__student__admission_number',
    )


@admin.register(FeePayment)
class FeePaymentAdmin(admin.ModelAdmin):

    list_display = (
        'student_fee',
        'amount',
        'payment_date',
        'payment_method',
        'received_by',
    )

    list_filter = (
        'payment_method',
        'payment_date',
    )

    search_fields = (
        'student_fee__enrollment__student__first_name',
        'student_fee__enrollment__student__admission_number',
        'transaction_id',
    )
