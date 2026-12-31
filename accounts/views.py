# from django.shortcuts import render,redirect
# from django.contrib.auth import authenticate,login,logout
# from django.contrib import messages
# from django.contrib.auth.decorators import login_required

# # Create your views here.
# def user_login(req):
#     if req.method=='POST':
#         username=req.POST.get('username')
#         password=req.POST.get('password')

#         user=authenticate(
#             req,
#             username=username,
#             password=password
#         )
# # matlab ki authentication successfull hai
#         if user is not None:
#             if user.is_active:
#                 login(req,user)
#                 return redirect('dashboard')
#         else:
#             messages.error(req,'Invalid username or password')
#     return render(req,'accounts/login.html')

# # def user_logout(req):
# #     logout(req)
# #     return redirect(login)

# from django.contrib.auth import logout
# from django.shortcuts import redirect


# def user_logout(request):
#     logout(request)
#     return redirect('login')







# @login_required
# def dashboard(request):

#     user = request.user

#     if user.role == 'ADMIN':
#         return render(request, 'accounts/admin_dashboard.html')

#     elif user.role == 'PRINCIPAL':
#         return render(request, 'accounts/principal_dashboard.html')

#     elif user.role == 'TEACHER':
#         return render(request, 'accounts/teacher_dashboard.html')

#     elif user.role == 'STUDENT':
#         return render(request, 'accounts/student_dashboard.html')

#     elif user.role == 'PARENT':
#         return render(request, 'accounts/parent_dashboard.html')

#     elif user.role == 'STAFF':
#         return render(request, 'accounts/staff_dashboard.html')

#     return redirect('login')




# @login_required
# def dashboard(request):




#     user = request.user

#     if user.role == 'ADMIN':
#         return render(request, 'accounts/admin_dashboard.html')

#     elif user.role == 'PRINCIPAL':
#         return render(request, 'accounts/principal_dashboard.html')

#     elif user.role == 'TEACHERS':
#         return render(request, 'accounts/teacher_dashboard.html')

#     elif user.role == 'STUDENT':
#         return render(request, 'accounts/student_dashboard.html')

#     elif user.role == 'PARENT':
#         return redirect('parent_dashboard')

#     elif user.role == 'STAFF':
#         return render(request, 'accounts/staff_dashboard.html')

#     return redirect('login')




# @login_required
# def dashboard(request):

#     user = request.user
    

#     print("LOGGED IN USER:", request.user.username)
#     print("USER ROLE:", request.user.role)

    
#     if user.role == 'ADMIN':
#         return render(request, 'accounts/admin_dashboard.html')

#     elif user.role == 'PRINCIPAL':
#         return render(request, 'accounts/principal_dashboard.html')

#     elif user.role == 'TEACHERS':
#         return render(request, 'accounts/teacher_dashboard.html')

#     elif user.role == 'STUDENT':
#         return render(request, 'accounts/student_dashboard.html')

#     elif user.role == 'PARENT':
#         return redirect('parent_dashboard')

#     elif user.role == 'STAFF':
#         return render(request, 'accounts/staff_dashboard.html')

#     return redirect('login')





# from django.shortcuts import render, redirect
# from django.contrib.auth import authenticate, login, logout
# from django.contrib import messages
# from django.contrib.auth.decorators import login_required


# def user_login(request):

#     if request.method == 'POST':

#         username = request.POST.get('username', '').strip()
#         password = request.POST.get('password', '')

#         if not username or not password:
#             messages.error(request, 'Please enter username and password.')
#             return render(request, 'accounts/login.html')

#         user = authenticate(
#             request,
#             username=username,
#             password=password
#         )

#         if user is not None and user.is_active:
#             login(request, user)
#             return redirect('dashboard')

#         messages.error(request, 'Invalid username or password.')

#     return render(request, 'accounts/login.html')


# def user_logout(request):

#     logout(request)
#     messages.success(request, 'You have been logged out successfully.')

#     return redirect('login')


# @login_required
# def dashboard(request):

#     user = request.user

#     if user.role == 'ADMIN':
#         return render(request, 'accounts/admin_dashboard.html')

#     elif user.role == 'PRINCIPAL':
#         return render(request, 'accounts/principal_dashboard.html')

#     elif user.role == 'TEACHERS':
#         return render(request, 'accounts/teacher_dashboard.html')

#     elif user.role == 'STUDENT':
#         return render(request, 'accounts/student_dashboard.html')

#     elif user.role == 'PARENT':
#         return redirect('parent_dashboard')

#     elif user.role == 'STAFF':
#         return render(request, 'accounts/staff_dashboard.html')

#     messages.error(request, 'Your account does not have a valid role.')
#     logout(request)

#     return redirect('login')




from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm


def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, 'Please enter username and password.')
            return render(request, 'accounts/login.html')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and user.is_active:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Invalid username or password.')

    return render(request, 'accounts/login.html')


def user_logout(request):

    logout(request)
    messages.success(request, 'You have been logged out successfully.')

    return redirect('login')


@login_required
def dashboard(request):

    user = request.user

    if user.role == 'ADMIN':
        return render(request, 'accounts/admin_dashboard.html')

    elif user.role == 'PRINCIPAL':
        return render(request, 'accounts/principal_dashboard.html')

    elif user.role == 'TEACHERS':
        return render(request, 'accounts/teacher_dashboard.html')

    elif user.role == 'STUDENT':
        return render(request, 'accounts/student_dashboard.html')

    elif user.role == 'PARENT':
        return redirect('parent_dashboard')

    elif user.role == 'STAFF':
        return render(request, 'accounts/staff_dashboard.html')

    messages.error(request, 'Your account does not have a valid role.')
    logout(request)

    return redirect('login')


# STAFF PROFILE
@login_required
def staff_profile(request):

    return render(request, 'accounts/staff_profile.html', {
        'user': request.user
    })


# SCHOOL INFORMATION
@login_required
def school_information(request):

    return render(request, 'accounts/school_information.html')


# ACCOUNT SETTINGS
@login_required
def account_settings(request):

    if request.method == 'POST':

        form = PasswordChangeForm(
            user=request.user,
            data=request.POST
        )

        if form.is_valid():

            user = form.save()
            update_session_auth_hash(request, user)

            messages.success(
                request,
                'Your password has been changed successfully.'
            )

            return redirect('account_settings')

        else:
            messages.error(
                request,
                'Please correct the errors below.'
            )

    else:
        form = PasswordChangeForm(user=request.user)

    return render(request, 'accounts/account_settings.html', {
        'form': form
    })
