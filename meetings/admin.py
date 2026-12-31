
from django.contrib import admin
from .models import Meeting


@admin.register(Meeting)
class MeetingAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'parent',
        'teacher',
        'meeting_date',
        'start_time',
        'end_time',
        'meeting_mode',
        'status',
    )

    list_filter = (
        'status',
        'meeting_mode',
        'meeting_date',
    )

    search_fields = (
        'student__first_name',
        'student__last_name',
        'parent__user__username',
        'teacher__user__username',
    )

    readonly_fields = (
        'created_at',
        'updated_at',
    )
