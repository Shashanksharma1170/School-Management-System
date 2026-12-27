from .forms import HomeworkCheckForm
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Homework
from .forms import HomeworkForm


def is_homework_admin(user):
    return user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL']


def can_manage_homework(user):
    return user.is_superuser or user.role in [
        'ADMIN', 'PRINCIPAL', 'TEACHERS'
    ]


@login_required
def create_homework(request):

    # Only teachers and school admins can create homework
    if not can_manage_homework(request.user):
        messages.error(request, 'You are not authorized to create homework.')
        return redirect('dashboard')

    if request.method == 'POST':
        form = HomeworkForm(request.POST, request.FILES)

        if form.is_valid():
            homework = form.save(commit=False)

            # Automatically save the logged-in teacher
            homework.assigned_by = request.user

            homework.save()

            messages.success(
                request,
                'Homework successfully assigned!'
            )

            return redirect('homework_list')

    else:
        form = HomeworkForm()

    return render(
        request,
        'homework/create_homework.html',
        {'form': form}
    )


@login_required
def homework_list(request):

    if not can_manage_homework(request.user):
        messages.error(request, 'You are not authorized to view this page.')
        return redirect('dashboard')

    homeworks = Homework.objects.select_related(
        'school_class',
        'section',
        'subject',
        'assigned_by'
    )

    # Teachers see only their own homework
    if request.user.role == 'TEACHERS' and not request.user.is_superuser:
        homeworks = homeworks.filter(assigned_by=request.user)

    return render(
        request,
        'homework/homework_list.html',
        {'homeworks': homeworks}
    )




from django.shortcuts import get_object_or_404
from django.utils import timezone

from academics.models import StudentEnrollment
from .models import HomeworkSubmission
from .forms import HomeworkSubmissionForm



@login_required
def student_homework_list(request):

    # Only students can access this page
    if request.user.role != 'STUDENT':
        messages.error(request, 'Only students can view homework.')
        return redirect('dashboard')

    # Get all sections in which this student is enrolled
    enrollments = StudentEnrollment.objects.filter(
        student__user=request.user
    )

    section_ids = enrollments.values_list('section_id', flat=True)

    # Show homework belonging to the student's sections
    homeworks = Homework.objects.filter(
        section_id__in=section_ids
    ).select_related(
        'school_class',
        'section',
        'subject',
        'assigned_by'
    ).order_by('-created_at')

    # Get student's previous submissions
    submissions = HomeworkSubmission.objects.filter(
        student__in=enrollments
    ).select_related('homework')

    submitted_homework_ids = submissions.values_list(
        'homework_id', flat=True
    )

    return render(
        request,
        'homework/student_homework_list.html',
        {
            'homeworks': homeworks,
            'submitted_homework_ids': submitted_homework_ids,
        }
    )


@login_required
def submit_homework(request, homework_id):

    # Only students can submit homework
    if request.user.role != 'STUDENT':
        messages.error(request, 'Only students can submit homework.')
        return redirect('dashboard')

    homework = get_object_or_404(
        Homework,
        pk=homework_id
    )

    # Verify that student belongs to this homework's section
    enrollment = get_object_or_404(
        StudentEnrollment,
        student__user=request.user,
        section=homework.section
    )

    # Prevent duplicate submissions
    already_submitted = HomeworkSubmission.objects.filter(
        homework=homework,
        student=enrollment
    ).exists()

    if already_submitted:
        messages.warning(request, 'You have already submitted this homework.')
        return redirect('student_homework_list')

    if request.method == 'POST':

        form = HomeworkSubmissionForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            submission = form.save(commit=False)

            submission.homework = homework
            submission.student = enrollment

            # Mark late submissions automatically
            if timezone.localdate() > homework.due_date:
                submission.status = 'LATE'
            else:
                submission.status = 'SUBMITTED'

            submission.save()

            messages.success(
                request,
                'Homework submitted successfully!'
            )

            return redirect('student_homework_list')

    else:
        form = HomeworkSubmissionForm()

    return render(
        request,
        'homework/submit_homework.html',
        {
            'form': form,
            'homework': homework,
        }
    )




@login_required
def teacher_homework_submissions(request):

    if request.user.role not in ['ADMIN', 'PRINCIPAL', 'TEACHERS'] and not request.user.is_superuser:
        messages.error(request, 'You are not authorized to view submissions.')
        return redirect('dashboard')

    submissions = HomeworkSubmission.objects.select_related(
        'homework',
        'student__student',
        'student__section',
        'student__student__user'
    ).order_by('-submitted_at')

    if request.user.role == 'TEACHERS' and not request.user.is_superuser:
        submissions = submissions.filter(
            homework__assigned_by=request.user
        )

    return render(
        request,
        'homework/teacher_homework_submissions.html',
        {
            'submissions': submissions,
        }
    )





@login_required
def check_homework_submission(request, submission_id):

    if request.user.role not in ['ADMIN', 'PRINCIPAL', 'TEACHERS'] and not request.user.is_superuser:
        messages.error(request, 'You are not authorized.')
        return redirect('dashboard')

    submission = get_object_or_404(
        HomeworkSubmission.objects.select_related(
            'homework',
            'student__student'
        ),
        pk=submission_id
    )

    # Teacher sirf apna assigned homework check kar sakta hai.
    if (
        request.user.role == 'TEACHERS'
        and not request.user.is_superuser
        and submission.homework.assigned_by != request.user
    ):
        messages.error(request, 'You cannot check this submission.')
        return redirect('teacher_homework_submissions')

    if request.method == 'POST':
        form = HomeworkCheckForm(request.POST, instance=submission)

        if form.is_valid():
            checked_submission = form.save(commit=False)
            checked_submission.status = 'CHECKED'
            checked_submission.checked_by = request.user
            checked_submission.checked_at = timezone.now()
            checked_submission.save()

            messages.success(request, 'Homework checked successfully!')
            return redirect('teacher_homework_submissions')

    else:
        form = HomeworkCheckForm(instance=submission)

    return render(
        request,
        'homework/check_homework_submission.html',
        {
            'form': form,
            'submission': submission,
        }
    )



@login_required
def student_homework_results(request):

    if request.user.role != 'STUDENT':
        messages.error(request, 'Only students can view their homework results.')
        return redirect('dashboard')

    enrollments = StudentEnrollment.objects.filter(
        student__user=request.user
    )

    submissions = HomeworkSubmission.objects.filter(
        student__in=enrollments
    ).select_related(
        'homework',
        'student__section',
        'homework__subject'
    ).order_by('-submitted_at')

    return render(
        request,
        'homework/student_homework_results.html',
        {
            'submissions': submissions,
        }
    )
