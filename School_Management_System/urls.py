
# from django.contrib import admin
# from django.urls import path,include

# from django.conf import settings
# from django.conf.urls.static import static



# urlpatterns = [
#     path('admin/', admin.site.urls),
#     # Apne app ke URLs yahan include karna
# ]

# if settings.DEBUG:
#     urlpatterns += static(
#         settings.MEDIA_URL,
#         document_root=settings.MEDIA_ROOT
#     )

# urlpatterns = [
#     path('admin/', admin.site.urls),
#     path('accounts/', include('accounts.urls')),
#     path('students/', include('students.urls')),
#     path('academics/', include('academics.urls')),
#     path('academics/', include('academics.urls')),
#     path('teachers/', include('teachers.urls')),
#     path('homework/', include('homework.urls')),

# ]



# if settings.DEBUG:
#     urlpatterns += static(
#         settings.MEDIA_URL,
#         document_root=settings.MEDIA_ROOT
#     )




from django.contrib import admin
from django.urls import path, include

from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),

    path('accounts/', include('accounts.urls')),
    path('students/', include('students.urls')),
    path('academics/', include('academics.urls')),
    path('teachers/', include('teachers.urls')),
    path('homework/', include('homework.urls')),
    path('notices/', include('notices.urls')),
    path('fees/', include('fees.urls')),
    path('expenses/', include('expenses.urls')),
    path('meetings/', include('meetings.urls')),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
