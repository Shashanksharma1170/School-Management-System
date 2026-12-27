
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect, get_object_or_404

from .models import Teacher
from .forms import TeacherForm


def is_school_admin(user):
    return user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL']


@login_required
@user_passes_test(is_school_admin)
def teacher_list(request):

    teachers = Teacher.objects.select_related(
        'user'
    ).order_by('employee_id')

    search = request.GET.get('search', '')

    if search:
        teachers = teachers.filter(
            user__first_name__icontains=search
        ) | teachers.filter(
            user__last_name__icontains=search
        ) | teachers.filter(
            employee_id__icontains=search
        )

    return render(
        request,
        'teachers/teacher_list.html',
        {
            'teachers': teachers,
            'search': search,
        }
    )


@login_required
@user_passes_test(is_school_admin)
def teacher_create(request):

    if request.method == 'POST':
        form = TeacherForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Teacher registered successfully!'
            )

            return redirect('teacher_list')

    else:
        form = TeacherForm()

    return render(
        request,
        'teachers/teacher_form.html',
        {'form': form}
    )





@login_required
@user_passes_test(is_school_admin)
def teacher_edit(request, pk):

    teacher = get_object_or_404(
        Teacher.objects.select_related('user'),
        pk=pk
    )

    if request.method == 'POST':
        form = TeacherForm(
            request.POST,
            instance=teacher
        )

        # Existing teacher ke user ko form mein allow karna.
        if form.is_valid():
            teacher = form.save()

            messages.success(
                request,
                'Teacher details updated successfully!'
            )

            return redirect('teacher_list')

    else:
        form = TeacherForm(
            instance=teacher,
            initial={
                'first_name': teacher.user.first_name,
                'last_name': teacher.user.last_name,
                'email': teacher.user.email,
            }
        )

    # Existing user ko edit karte waqt duplicate validation skip karne ke liye
    form.fields['user'].queryset = (
        form.fields['user'].queryset
        | Teacher.objects.filter(pk=teacher.pk).values_list('user', flat=True)
    ) if False else form.fields['user'].queryset

    return render(
        request,
        'teachers/teacher_form.html',
        {
            'form': form,
            'teacher': teacher,
        }
    )




@login_required
@user_passes_test(is_school_admin)
def teacher_detail(request, pk):

    teacher = get_object_or_404(
        Teacher.objects.select_related('user'),
        pk=pk
    )

    return render(
        request,
        'teachers/teacher_detail.html',
        {
            'teacher': teacher,
        }
    )



@login_required
@user_passes_test(is_school_admin)
def teacher_deactivate(request, pk):

    teacher = get_object_or_404(
        Teacher,
        pk=pk
    )

    if request.method == 'POST':

        teacher.status = 'INACTIVE'
        teacher.save(update_fields=['status', 'updated_at'])

        messages.success(
            request,
            'Teacher deactivated successfully!'
        )

        return redirect('teacher_list')

    return render(
        request,
        'teachers/teacher_deactivate.html',
        {
            'teacher': teacher,
        }
    )
