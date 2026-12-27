from django.contrib import admin
from .models import Student, Parent, StudentParent


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):

    list_display = (
        'admission_number',
        'first_name',
        'last_name',
        'gender',
        'admission_date',
        'status',
    )

    search_fields = (
        'admission_number',
        'first_name',
        'last_name',
    )

    list_filter = (
        'gender',
        'status',
        'admission_date',
    )


@admin.register(Parent)
class ParentAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'occupation',
        'alternate_phone',
    )


@admin.register(StudentParent)
class StudentParentAdmin(admin.ModelAdmin):

    list_display = (
        'student',
        'parent',
        'relationship',
    )