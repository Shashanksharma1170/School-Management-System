# # from django.contrib import admin
# # from django.contrib.auth.admin import UserAdmin
# # from . models import User
# # # Register your models here.

# # @admin.register(User)
# # class CustomUserAdmin(UserAdmin):
# #     fieldsets = (
# #         ('School Information', {
# #             "fields": (
# #                 'role',
# #                 'phone',
# #                 'profile_picture',
# #                 'date_of_birth',
# #                 'address',
# #             ),
# #         }),
# #     )
# #     list_display=(
# #         'username',
# #         'email',
# #         'role',
# #         'is_active',
# #         'is_staff',
# #     )
# #     list_filter=('role','is_active')





# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin
# from .models import User


# @admin.register(User)
# class CustomUserAdmin(UserAdmin):

#     fieldsets = UserAdmin.fieldsets + (
#         ('Additional Information', {
#             'fields': (
#                 'role',
#                 'phone',
#                 'address',
#             )
#         }),
#     )

#     list_display = (
#         'username',
#         'first_name',
#         'last_name',
#         'email',
#         'role',
#         'phone',
#     )




from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):

    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': (
                'username',
                'email',
                'first_name',
                'last_name',
                'role',
                'phone',
                'address',
                'password1',
                'password2',
                'is_active',
                'is_staff',
            ),
        }),
    )

    fieldsets = UserAdmin.fieldsets + (
        ('Additional Information', {
            'fields': ('role', 'phone', 'address'),
        }),
    )

    list_display = (
        'username',
        'first_name',
        'last_name',
        'email',
        'role',
        'phone',
        'is_active',
    )

    search_fields = (
        'username',
        'email',
        'first_name',
        'last_name',
    )
