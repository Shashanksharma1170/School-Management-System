
from django.contrib import admin
from .models import Homework, HomeworkSubmission


@admin.register(Homework)
class HomeworkAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'school_class',
        'section',
        'subject',
        'assigned_by',
        'assigned_date',
        'due_date',
    )

    list_filter = (
        'school_class',
        'section',
        'subject',
        'assigned_date',
        'due_date',
    )

    search_fields = (
        'title',
        'description',
        'subject__name',
    )

    readonly_fields = (
        'assigned_date',
        'created_at',
        'updated_at',
    )


@admin.register(HomeworkSubmission)
class HomeworkSubmissionAdmin(admin.ModelAdmin):

    list_display = (
        'homework',
        'student',
        'status',
        'marks_obtained',
        'submitted_at',
        'checked_by',
    )

    list_filter = (
        'status',
        'submitted_at',
    )

    search_fields = (
        'homework__title',
        'student__student__first_name',
        'student__student__last_name',
        'student__student__admission_number',
    )

    readonly_fields = (
        'submitted_at',
    )
