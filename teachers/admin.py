
from django.contrib import admin
from .models import Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):

    list_display = (
        'employee_id',
        'user',
        'qualification',
        'designation',
        'joining_date',
        'status',
    )

    search_fields = (
        'employee_id',
        'user__username',
        'user__first_name',
        'user__last_name',
        'user__email',
    )

    list_filter = (
        'status',
        'designation',
        'joining_date',
    )

    ordering = ('employee_id',)
