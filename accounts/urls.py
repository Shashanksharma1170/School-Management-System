# from django.urls import path
# from accounts.views import user_login,user_logout,dashboard

# urlpatterns = [
#     path('login/', user_login, name='login'),
#     path('logout/',user_logout, name='logout'),
#     path('dashboard/',dashboard, name='dashboard'),
# ]



from django.urls import path
from accounts.views import (
    user_login,
    user_logout,
    dashboard,
    staff_profile,
    school_information,
    account_settings
)

urlpatterns = [

    path('login/', user_login, name='login'),

    path('logout/', user_logout, name='logout'),

    path('dashboard/', dashboard, name='dashboard'),

    path('profile/', staff_profile, name='staff_profile'),

    path('school-information/', school_information, name='school_information'),

    path('account-settings/', account_settings, name='account_settings'),

]
