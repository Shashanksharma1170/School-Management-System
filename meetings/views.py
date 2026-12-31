
# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib import messages
# from django.contrib.auth.decorators import login_required
# from django.views.decorators.http import require_POST
# from django.http import HttpResponseForbidden
# from django.db.models import Q

# from .models import Meeting
# from .forms import MeetingBookingForm


# def is_school_admin(user):
#     return user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL']


# def get_parent_profile(user):
#     return getattr(user, 'parent_profile', None)


# def get_teacher_profile(user):
#     return getattr(user, 'teacher_profile', None)


# # ==========================================
# # PARENT: BOOK A MEETING
# # ==========================================

# @login_required
# def book_meeting(request):

#     parent = get_parent_profile(request.user)

#     if not parent:
#         return HttpResponseForbidden(
#             "Only parents can book meetings."
#         )

#     if request.method == 'POST':
#         form = MeetingBookingForm(
#             request.POST,
#             parent=parent
#         )

#         if form.is_valid():

#             meeting = form.save(commit=False)
#             meeting.parent = parent

#             # Check teacher's existing meeting slots
#             overlapping_meeting = Meeting.objects.filter(
#                 teacher=meeting.teacher,
#                 meeting_date=meeting.meeting_date,
#                 status__in=['PENDING', 'APPROVED'],
#                 start_time__lt=meeting.end_time,
#                 end_time__gt=meeting.start_time
#             ).exists()

#             if overlapping_meeting:
#                 form.add_error(
#                     None,
#                     "This teacher already has a meeting "
#                     "during the selected time."
#                 )
#             else:
#                 meeting.save()

#                 messages.success(
#                     request,
#                     "Your meeting request has been submitted successfully."
#                 )

#                 return redirect('my_meetings')

#     else:
#         form = MeetingBookingForm(parent=parent)

#     return render(
#         request,
#         'meetings/book_meeting.html',
#         {'form': form}
#     )


# # ==========================================
# # PARENT: VIEW OWN MEETINGS
# # ==========================================

# @login_required
# def my_meetings(request):

#     parent = get_parent_profile(request.user)

#     if not parent:
#         return HttpResponseForbidden(
#             "Only parents can access this page."
#         )

#     meetings = Meeting.objects.filter(
#         parent=parent
#     ).select_related(
#         'student',
#         'teacher',
#         'teacher__user'
#     )

#     return render(
#         request,
#         'meetings/my_meetings.html',
#         {'meetings': meetings}
#     )


# # ==========================================
# # PARENT: CANCEL OWN PENDING MEETING
# # ==========================================

# @login_required
# @require_POST
# def cancel_meeting(request, meeting_id):

#     parent = get_parent_profile(request.user)

#     if not parent:
#         return HttpResponseForbidden(
#             "Only parents can cancel meetings."
#         )

#     meeting = get_object_or_404(
#         Meeting,
#         id=meeting_id,
#         parent=parent
#     )

#     if meeting.status != 'PENDING':
#         messages.error(
#             request,
#             "Only pending meetings can be cancelled."
#         )
#     else:
#         meeting.status = 'CANCELLED'
#         meeting.save(update_fields=['status', 'updated_at'])

#         messages.success(
#             request,
#             "Meeting cancelled successfully."
#         )

#     return redirect('my_meetings')


# # ==========================================
# # TEACHER: VIEW OWN MEETINGS
# # ==========================================

# @login_required
# def teacher_meetings(request):

#     teacher = get_teacher_profile(request.user)

#     if not teacher:
#         return HttpResponseForbidden(
#             "Only teachers can access this page."
#         )

#     meetings = Meeting.objects.filter(
#         teacher=teacher
#     ).select_related(
#         'student',
#         'parent',
#         'parent__user'
#     )

#     return render(
#         request,
#         'meetings/teacher_meetings.html',
#         {'meetings': meetings}
#     )


# # ==========================================
# # TEACHER: APPROVE MEETING
# # ==========================================

# @login_required
# @require_POST
# def approve_meeting(request, meeting_id):

#     teacher = get_teacher_profile(request.user)

#     if not teacher:
#         return HttpResponseForbidden(
#             "Only teachers can approve meetings."
#         )

#     meeting = get_object_or_404(
#         Meeting,
#         id=meeting_id,
#         teacher=teacher
#     )

#     if meeting.status != 'PENDING':
#         messages.error(
#             request,
#             "This meeting is no longer pending."
#         )
#         return redirect('teacher_meetings')

#     conflict = Meeting.objects.filter(
#         teacher=teacher,
#         meeting_date=meeting.meeting_date,
#         status='APPROVED',
#         start_time__lt=meeting.end_time,
#         end_time__gt=meeting.start_time
#     ).exclude(id=meeting.id).exists()

#     if conflict:
#         messages.error(
#             request,
#             "You already have an approved meeting during this time."
#         )
#     else:
#         meeting.status = 'APPROVED'
#         meeting.teacher_response = request.POST.get(
#             'teacher_response', ''
#         )
#         meeting.save()

#         messages.success(
#             request,
#             "Meeting approved successfully."
#         )

#     return redirect('teacher_meetings')


# # ==========================================
# # TEACHER: REJECT MEETING
# # ==========================================

# @login_required
# @require_POST
# def reject_meeting(request, meeting_id):

#     teacher = get_teacher_profile(request.user)

#     if not teacher:
#         return HttpResponseForbidden(
#             "Only teachers can reject meetings."
#         )

#     meeting = get_object_or_404(
#         Meeting,
#         id=meeting_id,
#         teacher=teacher
#     )

#     if meeting.status != 'PENDING':
#         messages.error(
#             request,
#             "This meeting is no longer pending."
#         )
#     else:
#         meeting.status = 'REJECTED'
#         meeting.teacher_response = request.POST.get(
#             'teacher_response', ''
#         )
#         meeting.save()

#         messages.success(
#             request,
#             "Meeting rejected."
#         )

#     return redirect('teacher_meetings')


# # ==========================================
# # ADMIN: VIEW ALL MEETINGS
# # ==========================================

# @login_required
# def all_meetings(request):

#     if not is_school_admin(request.user):
#         return HttpResponseForbidden(
#             "You do not have permission to access this page."
#         )

#     meetings = Meeting.objects.select_related(
#         'student',
#         'parent',
#         'parent__user',
#         'teacher',
#         'teacher__user'
#     )

#     status = request.GET.get('status')

#     if status in dict(Meeting.STATUS_CHOICES):
#         meetings = meetings.filter(status=status)

#     return render(
#         request,
#         'meetings/all_meetings.html',
#         {'meetings': meetings}
#     )



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import HttpResponseForbidden

from .models import Meeting
from .forms import MeetingBookingForm, MeetingRescheduleForm


def is_school_admin(user):
    return user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL']


def get_parent_profile(user):
    return getattr(user, 'parent_profile', None)


def get_teacher_profile(user):
    return getattr(user, 'teacher_profile', None)


# ==========================================
# PARENT: BOOK A MEETING
# ==========================================

@login_required
def book_meeting(request):

    parent = get_parent_profile(request.user)

    if not parent:
        return HttpResponseForbidden("Only parents can book meetings.")

    if request.method == 'POST':
        form = MeetingBookingForm(request.POST, parent=parent)

        if form.is_valid():
            meeting = form.save(commit=False)
            meeting.parent = parent

            overlapping_meeting = Meeting.objects.filter(
                teacher=meeting.teacher,
                meeting_date=meeting.meeting_date,
                status__in=['PENDING', 'APPROVED'],
                start_time__lt=meeting.end_time,
                end_time__gt=meeting.start_time
            ).exists()

            if overlapping_meeting:
                form.add_error(
                    None,
                    "This teacher already has a meeting during the selected time."
                )
            else:
                meeting.save()

                messages.success(
                    request,
                    "Your meeting request has been submitted successfully."
                )

                return redirect('my_meetings')

    else:
        form = MeetingBookingForm(parent=parent)

    return render(
        request,
        'meetings/book_meeting.html',
        {'form': form}
    )


# ==========================================
# PARENT: VIEW OWN MEETINGS
# ==========================================

@login_required
def my_meetings(request):

    parent = get_parent_profile(request.user)

    if not parent:
        return HttpResponseForbidden("Only parents can access this page.")

    meetings = Meeting.objects.filter(
        parent=parent
    ).select_related(
        'student',
        'teacher',
        'teacher__user'
    )

    return render(
        request,
        'meetings/my_meetings.html',
        {'meetings': meetings}
    )


# ==========================================
# PARENT: CANCEL OWN PENDING MEETING
# ==========================================

@login_required
@require_POST
def cancel_meeting(request, meeting_id):

    parent = get_parent_profile(request.user)

    if not parent:
        return HttpResponseForbidden("Only parents can cancel meetings.")

    meeting = get_object_or_404(
        Meeting,
        id=meeting_id,
        parent=parent
    )

    if meeting.status != 'PENDING':
        messages.error(
            request,
            "Only pending meetings can be cancelled."
        )
    else:
        meeting.status = 'CANCELLED'
        meeting.save(update_fields=['status', 'updated_at'])

        messages.success(request, "Meeting cancelled successfully.")

    return redirect('my_meetings')


# ==========================================
# TEACHER: VIEW OWN MEETINGS
# ==========================================

@login_required
def teacher_meetings(request):

    teacher = get_teacher_profile(request.user)

    if not teacher:
        return HttpResponseForbidden("Only teachers can access this page.")

    meetings = Meeting.objects.filter(
        teacher=teacher
    ).select_related(
        'student',
        'parent',
        'parent__user'
    )

    return render(
        request,
        'meetings/teacher_meetings.html',
        {'meetings': meetings}
    )


# ==========================================
# TEACHER: APPROVE MEETING
# ==========================================

@login_required
@require_POST
def approve_meeting(request, meeting_id):

    teacher = get_teacher_profile(request.user)

    if not teacher:
        return HttpResponseForbidden("Only teachers can approve meetings.")

    meeting = get_object_or_404(
        Meeting,
        id=meeting_id,
        teacher=teacher
    )

    if meeting.status != 'PENDING':
        messages.error(request, "This meeting is no longer pending.")
        return redirect('teacher_meetings')

    conflict = Meeting.objects.filter(
        teacher=teacher,
        meeting_date=meeting.meeting_date,
        status='APPROVED',
        start_time__lt=meeting.end_time,
        end_time__gt=meeting.start_time
    ).exclude(id=meeting.id).exists()

    if conflict:
        messages.error(
            request,
            "You already have an approved meeting during this time."
        )
    else:
        meeting.status = 'APPROVED'
        meeting.teacher_response = request.POST.get(
            'teacher_response', ''
        )
        meeting.save()

        messages.success(request, "Meeting approved successfully.")

    return redirect('teacher_meetings')


# ==========================================
# TEACHER: REJECT MEETING
# ==========================================

@login_required
@require_POST
def reject_meeting(request, meeting_id):

    teacher = get_teacher_profile(request.user)

    if not teacher:
        return HttpResponseForbidden("Only teachers can reject meetings.")

    meeting = get_object_or_404(
        Meeting,
        id=meeting_id,
        teacher=teacher
    )

    if meeting.status != 'PENDING':
        messages.error(request, "This meeting is no longer pending.")
    else:
        meeting.status = 'REJECTED'
        meeting.teacher_response = request.POST.get(
            'teacher_response', ''
        )
        meeting.save()

        messages.success(request, "Meeting rejected.")

    return redirect('teacher_meetings')


# ==========================================
# TEACHER: RESCHEDULE APPROVED MEETING
# ==========================================

@login_required
def reschedule_meeting(request, meeting_id):

    teacher = get_teacher_profile(request.user)

    if not teacher:
        return HttpResponseForbidden(
            "Only teachers can reschedule meetings."
        )

    meeting = get_object_or_404(
        Meeting,
        id=meeting_id,
        teacher=teacher
    )

    if meeting.status != 'APPROVED':
        messages.error(
            request,
            "Only approved meetings can be rescheduled."
        )
        return redirect('teacher_meetings')

    if request.method == 'POST':
        form = MeetingRescheduleForm(
            request.POST,
            instance=meeting
        )

        if form.is_valid():

            updated_meeting = form.save(commit=False)

            conflict = Meeting.objects.filter(
                teacher=teacher,
                meeting_date=updated_meeting.meeting_date,
                status='APPROVED',
                start_time__lt=updated_meeting.end_time,
                end_time__gt=updated_meeting.start_time
            ).exclude(
                id=meeting.id
            ).exists()

            if conflict:
                form.add_error(
                    None,
                    "You already have another approved meeting during this time."
                )
            else:
                updated_meeting.teacher_response = (
                    "Meeting rescheduled by teacher."
                )
                updated_meeting.save()

                messages.success(
                    request,
                    "Meeting rescheduled successfully."
                )

                return redirect('teacher_meetings')

    else:
        form = MeetingRescheduleForm(instance=meeting)

    return render(
        request,
        'meetings/reschedule_meeting.html',
        {
            'form': form,
            'meeting': meeting
        }
    )


# ==========================================
# TEACHER: MARK MEETING AS COMPLETED
# ==========================================

@login_required
@require_POST
def complete_meeting(request, meeting_id):

    teacher = get_teacher_profile(request.user)

    if not teacher:
        return HttpResponseForbidden(
            "Only teachers can complete meetings."
        )

    meeting = get_object_or_404(
        Meeting,
        id=meeting_id,
        teacher=teacher
    )

    if meeting.status != 'APPROVED':
        messages.error(
            request,
            "Only approved meetings can be marked as completed."
        )
    else:
        meeting.status = 'COMPLETED'
        meeting.save(update_fields=['status', 'updated_at'])

        messages.success(
            request,
            "Meeting marked as completed successfully."
        )

    return redirect('teacher_meetings')


# ==========================================
# ADMIN: VIEW ALL MEETINGS
# ==========================================

@login_required
def all_meetings(request):

    if not is_school_admin(request.user):
        return HttpResponseForbidden(
            "You do not have permission to access this page."
        )

    meetings = Meeting.objects.select_related(
        'student',
        'parent',
        'parent__user',
        'teacher',
        'teacher__user'
    )

    status = request.GET.get('status')

    if status in dict(Meeting.STATUS_CHOICES):
        meetings = meetings.filter(status=status)

    return render(
        request,
        'meetings/all_meetings.html',
        {'meetings': meetings}
    )
