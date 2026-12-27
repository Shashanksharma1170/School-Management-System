
from django.contrib import admin
from .models import Notice


@admin.register(Notice)
class NoticeAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'audience',
        'published_by',
        'published_date',
        'expiry_date',
        'is_active',
        'is_pinned',
    )

    list_filter = (
        'audience',
        'is_active',
        'is_pinned',
        'published_date',
    )

    search_fields = (
        'title',
        'description',
        'published_by__username',
    )

    readonly_fields = (
        'published_date',
        'created_at',
        'updated_at',
    )

    ordering = ('-published_date',)
