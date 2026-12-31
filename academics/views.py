
# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib import messages
# from django.contrib.auth.decorators import login_required
# from django.contrib.auth.decorators import user_passes_test
# from django.db import transaction

# from .models import AcademicYear
# from .forms import AcademicYearForm


# def is_school_admin(user):
#     return (
#         user.is_superuser or
#         user.role in ['ADMIN', 'PRINCIPAL', 'TEACHERS']
#     )

# @login_required
# @user_passes_test(is_school_admin)
# def academic_year_list(request):

#     academic_years = AcademicYear.objects.all().order_by(
#         '-start_date'
#     )

#     context = {
#         'academic_years': academic_years
#     }

#     return render(
#         request,
#         'academics/academic_year_list.html',
#         context
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def academic_year_create(request):

#     if request.method == 'POST':

#         form = AcademicYearForm(request.POST)

#         if form.is_valid():

#             with transaction.atomic():

#                 academic_year = form.save(commit=False)

#                 # Only one academic year should be current.
#                 if academic_year.is_current:

#                     AcademicYear.objects.filter(
#                         is_current=True
#                     ).update(is_current=False)

#                 academic_year.save()

#             messages.success(
#                 request,
#                 'Academic year created successfully!'
#             )

#             return redirect('academic_year_list')

#     else:

#         form = AcademicYearForm()

#     return render(
#         request,
#         'academics/academic_year_form.html',
#         {'form': form}
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def academic_year_edit(request, pk):

#     academic_year = get_object_or_404(
#         AcademicYear,
#         pk=pk
#     )

#     if request.method == 'POST':

#         form = AcademicYearForm(
#             request.POST,
#             instance=academic_year
#         )

#         if form.is_valid():

#             with transaction.atomic():

#                 updated_year = form.save(commit=False)

#                 if updated_year.is_current:

#                     AcademicYear.objects.filter(
#                         is_current=True
#                     ).exclude(
#                         pk=updated_year.pk
#                     ).update(is_current=False)

#                 updated_year.save()

#             messages.success(
#                 request,
#                 'Academic year updated successfully!'
#             )

#             return redirect('academic_year_list')

#     else:

#         form = AcademicYearForm(
#             instance=academic_year
#         )

#     return render(
#         request,
#         'academics/academic_year_form.html',
#         {
#             'form': form,
#             'academic_year': academic_year
#         }
#     )
# from .models import AcademicYear, SchoolClass
# from .forms import AcademicYearForm, SchoolClassForm



# @login_required
# @user_passes_test(is_school_admin)
# def school_class_list(request):

#     # Get all school classes in correct sequence.
#     classes = SchoolClass.objects.all().order_by(
#         'numeric_order'
#     )

#     context = {
#         'classes': classes
#     }

#     return render(
#         request,
#         'academics/school_class_list.html',
#         context
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def school_class_create(request):

#     if request.method == 'POST':

#         form = SchoolClassForm(request.POST)

#         if form.is_valid():

#             form.save()

#             messages.success(
#                 request,
#                 'School class created successfully!'
#             )

#             return redirect('school_class_list')

#     else:

#         form = SchoolClassForm()

#     return render(
#         request,
#         'academics/school_class_form.html',
#         {'form': form}
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def school_class_edit(request, pk):

#     school_class = get_object_or_404(
#         SchoolClass,
#         pk=pk
#     )

#     if request.method == 'POST':

#         form = SchoolClassForm(
#             request.POST,
#             instance=school_class
#         )

#         if form.is_valid():

#             form.save()

#             messages.success(
#                 request,
#                 'School class updated successfully!'
#             )

#             return redirect('school_class_list')

#     else:

#         form = SchoolClassForm(
#             instance=school_class
#         )

#     context = {
#         'form': form,
#         'school_class': school_class
#     }

#     return render(
#         request,
#         'academics/school_class_form.html',
#         context
#     )


# from .models import AcademicYear, SchoolClass, Section
# from .forms import AcademicYearForm, SchoolClassForm, SectionForm



# @login_required
# @user_passes_test(is_school_admin)
# def section_list(request):

#     # Fetch sections with their related class and academic year.
#     sections = Section.objects.select_related(
#         'academic_year',
#         'school_class'
#     ).order_by(
#         'academic_year__start_date',
#         'school_class__numeric_order',
#         'name'
#     )

#     context = {
#         'sections': sections
#     }

#     return render(
#         request,
#         'academics/section_list.html',
#         context
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def section_create(request):

#     if request.method == 'POST':

#         form = SectionForm(request.POST)

#         if form.is_valid():

#             form.save()

#             messages.success(
#                 request,
#                 'Section created successfully!'
#             )

#             return redirect('section_list')

#     else:

#         form = SectionForm()

#     return render(
#         request,
#         'academics/section_form.html',
#         {'form': form}
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def section_edit(request, pk):

#     section = get_object_or_404(
#         Section,
#         pk=pk
#     )

#     if request.method == 'POST':

#         form = SectionForm(
#             request.POST,
#             instance=section
#         )

#         if form.is_valid():

#             form.save()

#             messages.success(
#                 request,
#                 'Section updated successfully!'
#             )

#             return redirect('section_list')

#     else:

#         form = SectionForm(
#             instance=section
#         )

#     context = {
#         'form': form,
#         'section': section
#     }

#     return render(
#         request,
#         'academics/section_form.html',
#         context
#     )


# from .models import Subject
# from .forms import SubjectForm


# @login_required
# @user_passes_test(is_school_admin)
# def subject_list(request):

#     subjects = Subject.objects.all().order_by('name')

#     return render(
#         request,
#         'academics/subject_list.html',
#         {'subjects': subjects}
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def subject_create(request):

#     if request.method == 'POST':

#         form = SubjectForm(request.POST)

#         if form.is_valid():

#             form.save()

#             messages.success(
#                 request,
#                 'Subject created successfully!'
#             )

#             return redirect('subject_list')

#     else:

#         form = SubjectForm()

#     return render(
#         request,
#         'academics/subject_form.html',
#         {'form': form}
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def subject_edit(request, pk):

#     subject = get_object_or_404(
#         Subject,
#         pk=pk
#     )

#     if request.method == 'POST':

#         form = SubjectForm(
#             request.POST,
#             instance=subject
#         )

#         if form.is_valid():

#             form.save()

#             messages.success(
#                 request,
#                 'Subject updated successfully!'
#             )

#             return redirect('subject_list')

#     else:

#         form = SubjectForm(instance=subject)

#     return render(
#         request,
#         'academics/subject_form.html',
#         {
#             'form': form,
#             'subject': subject
#         }
#     )



# from django.contrib.auth.decorators import login_required, user_passes_test
# from django.contrib import messages
# from django.shortcuts import render, redirect, get_object_or_404

# from .models import StudentEnrollment
# from .forms import StudentEnrollmentForm


# @login_required
# @user_passes_test(is_school_admin)
# def enrollment_list(request):

#     enrollments = StudentEnrollment.objects.select_related(
#         'student',
#         'section',
#         'section__school_class',
#         'academic_year'
#     ).order_by(
#         '-academic_year__start_date',
#         'section__school_class__numeric_order',
#         'roll_number'
#     )

#     return render(
#         request,
#         'academics/enrollment_list.html',
#         {'enrollments': enrollments}
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def enrollment_create(request):

#     if request.method == 'POST':

#         form = StudentEnrollmentForm(request.POST)

#         if form.is_valid():

#             form.save()

#             messages.success(
#                 request,
#                 'Student enrolled successfully!'
#             )

#             return redirect('enrollment_list')

#     else:
#         form = StudentEnrollmentForm()

#     return render(
#         request,
#         'academics/enrollment_form.html',
#         {'form': form}
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def enrollment_edit(request, pk):

#     enrollment = get_object_or_404(
#         StudentEnrollment,
#         pk=pk
#     )




#     if request.method == 'POST':

#         form = StudentEnrollmentForm(
#             request.POST,
#             instance=enrollment
#         )

#         if form.is_valid():

#             form.save()

#             messages.success(
#                 request,
#                 'Enrollment updated successfully!'
#             )

#             return redirect('enrollment_list')

#     else:

#         form = StudentEnrollmentForm(instance=enrollment)

#     return render(
#         request,
#         'academics/enrollment_form.html',
#         {
#             'form': form,
#             'enrollment': enrollment
#         }
#     )


# from django.db import transaction
# from django.utils import timezone
# from django.urls import reverse
# from .models import Attendance, StudentEnrollment, Section
# from .forms import AttendanceSessionForm



# @login_required
# # @user_passes_test(is_school_admin)
# @user_passes_test(lambda user: user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL', 'TEACHERS'])
# def attendance_mark(request):

#     if request.method == 'POST':

#         form = AttendanceSessionForm(request.POST)

#         if form.is_valid():

#             section = form.cleaned_data['section']
#             attendance_date = form.cleaned_data['date']

#             enrollments = StudentEnrollment.objects.filter(
#                 section=section,
#                 status='ACTIVE'
#             ).select_related(
#                 'student'
#             ).order_by('roll_number')

#             valid_statuses = dict(Attendance.STATUS_CHOICES)

#             attendance_data = []

#             for enrollment in enrollments:

#                 status = request.POST.get(
#                     f'attendance_{enrollment.pk}'
#                 )

#                 if status not in valid_statuses:
#                     form.add_error(
#                         None,
#                         f'Invalid attendance status for roll number '
#                         f'{enrollment.roll_number}.'
#                     )
#                     break

#                 attendance_data.append((enrollment, status))

#             if not form.errors:

#                 with transaction.atomic():

#                     for enrollment, status in attendance_data:

#                         Attendance.objects.update_or_create(
#                             enrollment=enrollment,
#                             date=attendance_date,
#                             defaults={
#                                 'status': status,
#                                 'marked_by': request.user,
#                             }
#                         )

#                 messages.success(
#                     request,
#                     'Class attendance saved successfully!'
#                 )

#                 return redirect(
#                     f"{reverse('attendance_mark')}?section={section.pk}"
#                     f"&date={attendance_date}"
#                 )

#     else:

#         form = AttendanceSessionForm(request.GET or None)

#     enrollments = []
#     existing_attendance = {}

#     if form.is_bound and form.is_valid():

#         section = form.cleaned_data['section']
#         attendance_date = form.cleaned_data['date']

#         enrollments = list(
#             StudentEnrollment.objects.filter(
#                 section=section,
#                 status='ACTIVE'
#             ).select_related(
#                 'student'
#             ).order_by('roll_number')
#         )

#         # Existing attendance records fetch karo.
#         existing_attendance = {
#             record.enrollment_id: record.status
#             for record in Attendance.objects.filter(
#                 enrollment__in=enrollments,
#                 date=attendance_date
#             )
#         }

#         # Har enrollment ke saath existing status attach karo.
#         for enrollment in enrollments:

#             enrollment.current_attendance = existing_attendance.get(
#                 enrollment.pk,
#                 ''
#             )

#     return render(
#         request,
#         'academics/attendance_mark.html',
#         {
#             'form': form,
#             'enrollments': enrollments,
#             'existing_attendance': existing_attendance,
#             'attendance_choices': Attendance.STATUS_CHOICES,
#         }
#     )



# @login_required
# @user_passes_test(is_school_admin)
# def attendance_report(request):

#     # Get all sections for dropdown
#     sections = Section.objects.select_related(
#         'academic_year',
#         'school_class'
#     ).order_by(
#         '-academic_year__start_date',
#         'school_class__numeric_order',
#         'name'
#     )

#     # Get filter values from URL
#     selected_section = request.GET.get('section')
#     selected_date = request.GET.get('date')
#     selected_status = request.GET.get('status')

#     # Start with all attendance records
#     attendance_records = Attendance.objects.select_related(
#         'enrollment__student',
#         'enrollment__section__school_class',
#         'enrollment__section__academic_year',
#         'marked_by'
#     ).all()

#     # Filter by section
#     if selected_section:
#         attendance_records = attendance_records.filter(
#             enrollment__section_id=selected_section
#         )

#     # Filter by date
#     if selected_date:
#         attendance_records = attendance_records.filter(
#             date=selected_date
#         )

#     # Filter by status
#     if selected_status:
#         attendance_records = attendance_records.filter(
#             status=selected_status
#         )

#     attendance_records = attendance_records.order_by(
#         '-date',
#         'enrollment__roll_number'
#     )

#     return render(
#         request,
#         'academics/attendance_report.html',
#         {
#             'sections': sections,
#             'attendance_records': attendance_records,
#             'selected_section': selected_section,
#             'selected_date': selected_date,
#             'selected_status': selected_status,
#             'status_choices': Attendance.STATUS_CHOICES,
#         }
#     )



# import calendar
# from datetime import date
# from django.db.models import Count, Q



# @login_required
# @user_passes_test(is_school_admin)
# def monthly_attendance_report(request):

#     # Get selected month from GET request
#     selected_month = request.GET.get(
#         'month',
#         date.today().strftime('%Y-%m')
#     )

#     # Get selected section
#     selected_section = request.GET.get('section', '')

#     # Convert month string into start and end dates
#     try:
#         year, month = map(int, selected_month.split('-'))

#         start_date = date(year, month, 1)

#         last_day = calendar.monthrange(year, month)[1]

#         end_date = date(year, month, last_day)

#     except (ValueError, TypeError):
#         year = date.today().year
#         month = date.today().month

#         selected_month = date.today().strftime('%Y-%m')

#         start_date = date(year, month, 1)

#         last_day = calendar.monthrange(year, month)[1]

#         end_date = date(year, month, last_day)

#     # Get all sections
#     sections = Section.objects.select_related(
#         'academic_year',
#         'school_class'
#     ).order_by(
#         '-academic_year__start_date',
#         'school_class__numeric_order',
#         'name'
#     )

#     # Get student enrollments
#     enrollments = StudentEnrollment.objects.select_related(
#         'student',
#         'section__school_class',
#         'section__academic_year'
#     ).annotate(

#         # Count total attendance records
#         total_days=Count(
#             'attendance_records',
#             filter=Q(
#                 attendance_records__date__range=(
#                     start_date,
#                     end_date
#                 )
#             )
#         ),

#         # Count present days
#         present_days=Count(
#             'attendance_records',
#             filter=Q(
#                 attendance_records__date__range=(
#                     start_date,
#                     end_date
#                 ),
#                 attendance_records__status='PRESENT'
#             )
#         ),

#         # Count absent days
#         absent_days=Count(
#             'attendance_records',
#             filter=Q(
#                 attendance_records__date__range=(
#                     start_date,
#                     end_date
#                 ),
#                 attendance_records__status='ABSENT'
#             )
#         ),

#         # Count late days
#         late_days=Count(
#             'attendance_records',
#             filter=Q(
#                 attendance_records__date__range=(
#                     start_date,
#                     end_date
#                 ),
#                 attendance_records__status='LATE'
#             )
#         ),

#         # Count half days
#         half_days=Count(
#             'attendance_records',
#             filter=Q(
#                 attendance_records__date__range=(
#                     start_date,
#                     end_date
#                 ),
#                 attendance_records__status='HALF_DAY'
#             )
#         )

#     ).filter(
#         total_days__gt=0
#     )

#     # Apply section filter
#     if selected_section:
#         enrollments = enrollments.filter(
#             section_id=selected_section
#         )

#     # Calculate attendance percentage
#     for enrollment in enrollments:

#         if enrollment.total_days > 0:

#             # Present and Late count as 1 day.
#             # Half Day counts as 0.5 day.
#             effective_present = (
#                 enrollment.present_days
#                 + enrollment.late_days
#                 + (enrollment.half_days * 0.5)
#             )

#             enrollment.attendance_percentage = round(
#                 (effective_present / enrollment.total_days) * 100,
#                 2
#             )

#         else:
#             enrollment.attendance_percentage = 0

#     return render(
#         request,
#         'academics/monthly_attendance_report.html',
#         {
#             'sections': sections,
#             'enrollments': enrollments,
#             'selected_month': selected_month,
#             'selected_section': selected_section,
#         }
#     )


# from .forms import TeacherSubjectAssignmentForm
# from .models import TeacherSubjectAssignment



# @login_required
# @user_passes_test(is_school_admin)
# def teacher_assignment_list(request):

#     assignments = TeacherSubjectAssignment.objects.select_related(
#         'teacher__user',
#         'class_subject__subject',
#         'class_subject__school_class',
#         'section',
#         'academic_year',
#     ).order_by('teacher__employee_id')

#     return render(
#         request,
#         'academics/teacher_assignment_list.html',
#         {'assignments': assignments}
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def teacher_assignment_create(request):

#     if request.method == 'POST':
#         form = TeacherSubjectAssignmentForm(request.POST)

#         if form.is_valid():
#             form.save()
#             messages.success(
#                 request,
#                 'Teacher subject assignment created successfully.'
#             )
#             return redirect('teacher_assignment_list')

#     else:
#         form = TeacherSubjectAssignmentForm()

#     return render(
#         request,
#         'academics/teacher_assignment_form.html',
#         {'form': form}
#     )


# from .forms import TimetableForm
# from .models import Timetable

# @login_required
# @user_passes_test(is_school_admin)
# def timetable_list(request):

#     timetables = Timetable.objects.select_related(
#         'assignment__teacher__user',
#         'assignment__class_subject__subject',
#         'assignment__class_subject__school_class',
#         'assignment__section',
#         'assignment__academic_year',
#     ).order_by('day', 'period_number')

#     return render(
#         request,
#         'academics/timetable_list.html',
#         {'timetables': timetables}
#     )


# @login_required
# @user_passes_test(is_school_admin)
# def timetable_create(request):

#     if request.method == 'POST':
#         form = TimetableForm(request.POST)

#         if form.is_valid():
#             form.save()

#             messages.success(
#                 request,
#                 'Timetable created successfully!'
#             )

#             return redirect('timetable_list')

#     else:
#         form = TimetableForm()

#     return render(
#         request,
#         'academics/timetable_form.html',
#         {'form': form}
#     )


# timetables = Timetable.objects.filter(
#     is_active=True
# ).select_related(
#     'assignment__teacher__user',
#     'assignment__class_subject__subject',
#     'assignment__class_subject__school_class',
#     'assignment__section',
#     'assignment__academic_year',
# ).order_by('day', 'period_number')



# @login_required
# @user_passes_test(is_school_admin)
# def timetable_edit(request, pk):

#     timetable = get_object_or_404(
#         Timetable,
#         pk=pk,
#         is_active=True
#     )

#     if request.method == 'POST':
#         form = TimetableForm(
#             request.POST,
#             instance=timetable
#         )

#         if form.is_valid():
#             form.save()

#             messages.success(
#                 request,
#                 'Timetable updated successfully!'
#             )

#             return redirect('timetable_list')

#     else:
#         form = TimetableForm(instance=timetable)

#     return render(
#         request,
#         'academics/timetable_form.html',
#         {
#             'form': form,
#             'timetable': timetable,
#         }
#     )



# @login_required
# @user_passes_test(is_school_admin)
# def timetable_deactivate(request, pk):

#     timetable = get_object_or_404(
#         Timetable,
#         pk=pk,
#         is_active=True
#     )

#     if request.method == 'POST':

#         timetable.is_active = False
#         timetable.save(update_fields=['is_active'])

#         messages.success(
#             request,
#             'Timetable cancelled successfully!'
#         )

#         return redirect('timetable_list')

#     return render(
#         request,
#         'academics/timetable_deactivate.html',
#         {'timetable': timetable}
#     )


# from .models import Section, Timetable

# @login_required
# @user_passes_test(is_school_admin)
# def weekly_timetable(request):

#     sections = Section.objects.select_related(
#         'school_class',
#         'academic_year'
#     ).all()

#     selected_section_id = request.GET.get('section')

#     selected_section = None
#     timetable_data = {}

#     if selected_section_id:
#         selected_section = get_object_or_404(
#             Section,
#             pk=selected_section_id
#         )

#         entries = Timetable.objects.filter(
#             assignment__section=selected_section,
#             assignment__academic_year=selected_section.academic_year,
#             is_active=True
#         ).select_related(
#             'assignment__teacher__user',
#             'assignment__class_subject__subject'
#         ).order_by('period_number')

#         for entry in entries:
#             timetable_data.setdefault(entry.day, {})
#             timetable_data[entry.day][entry.period_number] = entry

#     return render(
#         request,
#         'academics/weekly_timetable.html',
#         {
#             'sections': sections,
#             'selected_section': selected_section,
#             'timetable_data': timetable_data,
#             'days': Timetable.DAY_CHOICES,
#             'periods': range(1, 9),
#         }
#     )



# from django.shortcuts import render, redirect
# from django.contrib import messages
# from django.contrib.auth.decorators import login_required, user_passes_test
# from .forms import ExamResultForm



# def is_school_admin(user):
#     return user.is_authenticated and (
#         user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL', 'STAFF']
#     )

# # @login_required
# # @user_passes_test(is_school_admin)
# # def exam_marks_entry(request):
# @login_required
# @user_passes_test(lambda user: user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL', 'TEACHERS'])
# def exam_marks_entry(request):

#     if request.method == 'POST':
#         form = ExamResultForm(request.POST)

#         if form.is_valid():
#             result = form.save(commit=False)
#             result.full_clean()
#             result.save()

#             messages.success(
#                 request,
#                 'Student marks successfully saved!'
#             )

#             return redirect('exam_marks_entry')

#     else:
#         form = ExamResultForm()

#     return render(
#         request,
#         'academics/exam_marks_entry.html',
#         {'form': form}
#     )


# from .models import ExamResult, Exam

# # @login_required
# # @user_passes_test(is_school_admin)

# @login_required
# @user_passes_test(lambda user: user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL', 'TEACHERS'])
# def exam_result_report(request):

#     results = ExamResult.objects.select_related(
#         'enrollment__student',
#         'exam_schedule__exam',
#         'exam_schedule__subject',
#         'exam_schedule__section'
#     ).order_by(
#         'enrollment__roll_number'
#     )

#     selected_exam = request.GET.get('exam')

#     if selected_exam:
#         results = results.filter(
#             exam_schedule__exam_id=selected_exam
#         )

#     exams = Exam.objects.all().order_by('-start_date')

#     context = {
#         'results': results,
#         'exams': exams,
#         'selected_exam': selected_exam,
#     }

#     return render(
#         request,
#         'academics/exam_result_report.html',
#         context
#     )


# from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
# from .models import ExamResult


# @login_required
# def student_exam_results(request):

#     if request.user.role != 'STUDENT':
#         messages.error(
#             request,
#             'You are not authorized to view student results.'
#         )
#         return redirect('dashboard')

#     results = ExamResult.objects.filter(
#         enrollment__student__user=request.user
#     ).select_related(
#         'enrollment__student',
#         'exam_schedule__exam',
#         'exam_schedule__subject',
#         'exam_schedule__section'
#     ).order_by(
#         '-exam_schedule__exam__start_date'
#     )

#     return render(
#         request,
#         'academics/student_exam_results.html',
#         {'results': results}
#     )


# from django.db.models import Sum
# from django.shortcuts import get_object_or_404
# from students.models import Student


# @login_required
# def student_report_card(request, student_id, exam_id):
#     # testing

#     print("========== REPORT CARD VIEW CALLED ==========")

#     student = get_object_or_404(
#         Student,
#         id=student_id
#     )
# # testinh
#     print("LOGIN USER:", request.user.username)
#     print("USER ROLE:", request.user.role)
#     print("IS SUPERUSER:", request.user.is_superuser)
#     print("STUDENT ID:", student.id)
#     print("STUDENT USER ID:", student.user_id)
#     # Student apna hi report card dekh sakta hai.
#     # Admin aur Principal kisi bhi student ka dekh sakte hain.
#     # if (
#     #     request.user.role == 'STUDENT'
#     #     and student.user_id != request.user.id
#     # ):
#     #     messages.error(request, 'You are not authorized.')
#     #     return redirect('dashboard')


#     if (
#        request.user.role == 'STUDENT'
#        and not request.user.is_superuser
#        and student.user_id != request.user.id
#        ):
#       messages.error(request, 'You are not authorized.')
#       return redirect('dashboard')


#     if not (
#         request.user.is_superuser
#         or request.user.role in ['ADMIN', 'PRINCIPAL', 'STUDENT']
#     ):
#         messages.error(request, 'You are not authorized.')
#         return redirect('dashboard')

#     results = ExamResult.objects.filter(
#         enrollment__student=student,
#         exam_schedule__exam_id=exam_id
#     ).select_related(
#         'exam_schedule__exam',
#         'exam_schedule__subject'
#     ).order_by('exam_schedule__subject__name')


#     # testing
#     print("RESULT COUNT:", results.count())



#     # testing

#     print("REPORT CARD VIEW CALLED")
#     print("STUDENT:", student)
#     print("EXAM ID:", exam_id)
#     print("RESULT COUNT:", results.count())

#     if not results.exists():
#         messages.error(request, 'No results found for this exam.')
#         return redirect('dashboard')

#     total_marks = sum(
#         result.exam_schedule.max_marks for result in results
#     )

#     obtained_marks = sum(
#         result.obtained_marks for result in results
#     )

#     percentage = (
#         round(float(obtained_marks) / total_marks * 100, 2)
#         if total_marks else 0
#     )

#     overall_status = (
#         'PASS'
#         if all(result.result_status == 'PASS' for result in results)
#         else 'FAIL'
#     )

#     context = {
#         'student': student,
#         'results': results,
#         'exam': results[0].exam_schedule.exam,
#         'total_marks': total_marks,
#         'obtained_marks': obtained_marks,
#         'percentage': percentage,
#         'overall_status': overall_status,
#     }

#     return render(
#         request,
#         'academics/student_report_card.html',
#         context
#     )












import calendar
from datetime import date

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db import transaction
from django.db.models import Count, Q
from django.urls import reverse

from students.models import Student

from .models import (
    AcademicYear,
    SchoolClass,
    Section,
    Subject,
    StudentEnrollment,
    Attendance,
    TeacherSubjectAssignment,
    Timetable,
    ExamResult,
    Exam,
)

from .forms import (
    AcademicYearForm,
    SchoolClassForm,
    SectionForm,
    SubjectForm,
    StudentEnrollmentForm,
    AttendanceSessionForm,
    TeacherSubjectAssignmentForm,
    TimetableForm,
    ExamResultForm,
)


# =====================================================
# PERMISSION FUNCTIONS
# =====================================================

def is_school_admin(user):
    """
    Access for ADMIN, PRINCIPAL and TEACHERS.
    STAFF is intentionally excluded from management access.
    """
    return user.is_authenticated and (
        user.is_superuser or
        user.role in ['ADMIN', 'PRINCIPAL', 'TEACHERS']
    )


def can_view_staff_reports(user):
    """
    Read-only report access for STAFF as well.
    """
    return user.is_authenticated and (
        user.is_superuser or
        user.role in ['ADMIN', 'PRINCIPAL', 'TEACHERS', 'STAFF']
    )


# =====================================================
# ACADEMIC YEAR
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def academic_year_list(request):

    academic_years = AcademicYear.objects.all().order_by(
        '-start_date'
    )

    return render(
        request,
        'academics/academic_year_list.html',
        {'academic_years': academic_years}
    )


@login_required
@user_passes_test(is_school_admin)
def academic_year_create(request):

    if request.method == 'POST':

        form = AcademicYearForm(request.POST)

        if form.is_valid():

            with transaction.atomic():

                academic_year = form.save(commit=False)

                if academic_year.is_current:
                    AcademicYear.objects.filter(
                        is_current=True
                    ).update(is_current=False)

                academic_year.save()

            messages.success(
                request,
                'Academic year created successfully!'
            )

            return redirect('academic_year_list')

    else:
        form = AcademicYearForm()

    return render(
        request,
        'academics/academic_year_form.html',
        {'form': form}
    )


@login_required
@user_passes_test(is_school_admin)
def academic_year_edit(request, pk):

    academic_year = get_object_or_404(
        AcademicYear,
        pk=pk
    )

    if request.method == 'POST':

        form = AcademicYearForm(
            request.POST,
            instance=academic_year
        )

        if form.is_valid():

            with transaction.atomic():

                updated_year = form.save(commit=False)

                if updated_year.is_current:
                    AcademicYear.objects.filter(
                        is_current=True
                    ).exclude(
                        pk=updated_year.pk
                    ).update(is_current=False)

                updated_year.save()

            messages.success(
                request,
                'Academic year updated successfully!'
            )

            return redirect('academic_year_list')

    else:
        form = AcademicYearForm(instance=academic_year)

    return render(
        request,
        'academics/academic_year_form.html',
        {
            'form': form,
            'academic_year': academic_year
        }
    )


# =====================================================
# SCHOOL CLASSES
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def school_class_list(request):

    classes = SchoolClass.objects.all().order_by(
        'numeric_order'
    )

    return render(
        request,
        'academics/school_class_list.html',
        {'classes': classes}
    )


@login_required
@user_passes_test(is_school_admin)
def school_class_create(request):

    if request.method == 'POST':

        form = SchoolClassForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'School class created successfully!'
            )

            return redirect('school_class_list')

    else:
        form = SchoolClassForm()

    return render(
        request,
        'academics/school_class_form.html',
        {'form': form}
    )


@login_required
@user_passes_test(is_school_admin)
def school_class_edit(request, pk):

    school_class = get_object_or_404(
        SchoolClass,
        pk=pk
    )

    if request.method == 'POST':

        form = SchoolClassForm(
            request.POST,
            instance=school_class
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'School class updated successfully!'
            )

            return redirect('school_class_list')

    else:
        form = SchoolClassForm(instance=school_class)

    return render(
        request,
        'academics/school_class_form.html',
        {
            'form': form,
            'school_class': school_class
        }
    )


# =====================================================
# SECTIONS
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def section_list(request):

    sections = Section.objects.select_related(
        'academic_year',
        'school_class'
    ).order_by(
        'academic_year__start_date',
        'school_class__numeric_order',
        'name'
    )

    return render(
        request,
        'academics/section_list.html',
        {'sections': sections}
    )


@login_required
@user_passes_test(is_school_admin)
def section_create(request):

    if request.method == 'POST':

        form = SectionForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Section created successfully!'
            )

            return redirect('section_list')

    else:
        form = SectionForm()

    return render(
        request,
        'academics/section_form.html',
        {'form': form}
    )


@login_required
@user_passes_test(is_school_admin)
def section_edit(request, pk):

    section = get_object_or_404(
        Section,
        pk=pk
    )

    if request.method == 'POST':

        form = SectionForm(
            request.POST,
            instance=section
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Section updated successfully!'
            )

            return redirect('section_list')

    else:
        form = SectionForm(instance=section)

    return render(
        request,
        'academics/section_form.html',
        {
            'form': form,
            'section': section
        }
    )


# =====================================================
# SUBJECTS
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def subject_list(request):

    subjects = Subject.objects.all().order_by('name')

    return render(
        request,
        'academics/subject_list.html',
        {'subjects': subjects}
    )


@login_required
@user_passes_test(is_school_admin)
def subject_create(request):

    if request.method == 'POST':

        form = SubjectForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Subject created successfully!'
            )

            return redirect('subject_list')

    else:
        form = SubjectForm()

    return render(
        request,
        'academics/subject_form.html',
        {'form': form}
    )


@login_required
@user_passes_test(is_school_admin)
def subject_edit(request, pk):

    subject = get_object_or_404(
        Subject,
        pk=pk
    )

    if request.method == 'POST':

        form = SubjectForm(
            request.POST,
            instance=subject
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Subject updated successfully!'
            )

            return redirect('subject_list')

    else:
        form = SubjectForm(instance=subject)

    return render(
        request,
        'academics/subject_form.html',
        {
            'form': form,
            'subject': subject
        }
    )


# =====================================================
# STUDENT ENROLLMENT
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def enrollment_list(request):

    enrollments = StudentEnrollment.objects.select_related(
        'student',
        'section',
        'section__school_class',
        'academic_year'
    ).order_by(
        '-academic_year__start_date',
        'section__school_class__numeric_order',
        'roll_number'
    )

    return render(
        request,
        'academics/enrollment_list.html',
        {'enrollments': enrollments}
    )


@login_required
@user_passes_test(is_school_admin)
def enrollment_create(request):

    if request.method == 'POST':

        form = StudentEnrollmentForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Student enrolled successfully!'
            )

            return redirect('enrollment_list')

    else:
        form = StudentEnrollmentForm()

    return render(
        request,
        'academics/enrollment_form.html',
        {'form': form}
    )


@login_required
@user_passes_test(is_school_admin)
def enrollment_edit(request, pk):

    enrollment = get_object_or_404(
        StudentEnrollment,
        pk=pk
    )

    if request.method == 'POST':

        form = StudentEnrollmentForm(
            request.POST,
            instance=enrollment
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Enrollment updated successfully!'
            )

            return redirect('enrollment_list')

    else:
        form = StudentEnrollmentForm(instance=enrollment)

    return render(
        request,
        'academics/enrollment_form.html',
        {
            'form': form,
            'enrollment': enrollment
        }
    )


# =====================================================
# ATTENDANCE MARKING
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def attendance_mark(request):

    if request.method == 'POST':

        form = AttendanceSessionForm(request.POST)

        if form.is_valid():

            section = form.cleaned_data['section']
            attendance_date = form.cleaned_data['date']

            enrollments = StudentEnrollment.objects.filter(
                section=section,
                status='ACTIVE'
            ).select_related(
                'student'
            ).order_by('roll_number')

            valid_statuses = dict(Attendance.STATUS_CHOICES)

            attendance_data = []

            for enrollment in enrollments:

                status = request.POST.get(
                    f'attendance_{enrollment.pk}'
                )

                if status not in valid_statuses:

                    form.add_error(
                        None,
                        f'Invalid attendance status for roll number '
                        f'{enrollment.roll_number}.'
                    )

                    break

                attendance_data.append(
                    (enrollment, status)
                )

            if not form.errors:

                with transaction.atomic():

                    for enrollment, status in attendance_data:

                        Attendance.objects.update_or_create(
                            enrollment=enrollment,
                            date=attendance_date,
                            defaults={
                                'status': status,
                                'marked_by': request.user,
                            }
                        )

                messages.success(
                    request,
                    'Class attendance saved successfully!'
                )

                return redirect(
                    f"{reverse('attendance_mark')}?section={section.pk}"
                    f"&date={attendance_date}"
                )

    else:
        form = AttendanceSessionForm(request.GET or None)

    enrollments = []
    existing_attendance = {}

    if form.is_bound and form.is_valid():

        section = form.cleaned_data['section']
        attendance_date = form.cleaned_data['date']

        enrollments = list(
            StudentEnrollment.objects.filter(
                section=section,
                status='ACTIVE'
            ).select_related(
                'student'
            ).order_by('roll_number')
        )

        existing_attendance = {
            record.enrollment_id: record.status
            for record in Attendance.objects.filter(
                enrollment__in=enrollments,
                date=attendance_date
            )
        }

        for enrollment in enrollments:

            enrollment.current_attendance = (
                existing_attendance.get(enrollment.pk, '')
            )

    return render(
        request,
        'academics/attendance_mark.html',
        {
            'form': form,
            'enrollments': enrollments,
            'existing_attendance': existing_attendance,
            'attendance_choices': Attendance.STATUS_CHOICES,
        }
    )


# =====================================================
# ATTENDANCE REPORT
# STAFF HAS READ-ONLY ACCESS
# =====================================================

@login_required
@user_passes_test(can_view_staff_reports)
def attendance_report(request):

    sections = Section.objects.select_related(
        'academic_year',
        'school_class'
    ).order_by(
        '-academic_year__start_date',
        'school_class__numeric_order',
        'name'
    )

    selected_section = request.GET.get('section')
    selected_date = request.GET.get('date')
    selected_status = request.GET.get('status')

    attendance_records = Attendance.objects.select_related(
        'enrollment__student',
        'enrollment__section__school_class',
        'enrollment__section__academic_year',
        'marked_by'
    ).all()

    if selected_section:
        attendance_records = attendance_records.filter(
            enrollment__section_id=selected_section
        )

    if selected_date:
        attendance_records = attendance_records.filter(
            date=selected_date
        )

    if selected_status:
        attendance_records = attendance_records.filter(
            status=selected_status
        )

    attendance_records = attendance_records.order_by(
        '-date',
        'enrollment__roll_number'
    )

    return render(
        request,
        'academics/attendance_report.html',
        {
            'sections': sections,
            'attendance_records': attendance_records,
            'selected_section': selected_section,
            'selected_date': selected_date,
            'selected_status': selected_status,
            'status_choices': Attendance.STATUS_CHOICES,
        }
    )


# =====================================================
# MONTHLY ATTENDANCE REPORT
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def monthly_attendance_report(request):

    selected_month = request.GET.get(
        'month',
        date.today().strftime('%Y-%m')
    )

    selected_section = request.GET.get('section', '')

    try:

        year, month = map(
            int,
            selected_month.split('-')
        )

        start_date = date(year, month, 1)

        last_day = calendar.monthrange(
            year,
            month
        )[1]

        end_date = date(
            year,
            month,
            last_day
        )

    except (ValueError, TypeError):

        year = date.today().year
        month = date.today().month

        selected_month = date.today().strftime('%Y-%m')

        start_date = date(year, month, 1)

        last_day = calendar.monthrange(
            year,
            month
        )[1]

        end_date = date(
            year,
            month,
            last_day
        )

    sections = Section.objects.select_related(
        'academic_year',
        'school_class'
    ).order_by(
        '-academic_year__start_date',
        'school_class__numeric_order',
        'name'
    )

    enrollments = StudentEnrollment.objects.select_related(
        'student',
        'section__school_class',
        'section__academic_year'
    ).annotate(

        total_days=Count(
            'attendance_records',
            filter=Q(
                attendance_records__date__range=(
                    start_date,
                    end_date
                )
            )
        ),

        present_days=Count(
            'attendance_records',
            filter=Q(
                attendance_records__date__range=(
                    start_date,
                    end_date
                ),
                attendance_records__status='PRESENT'
            )
        ),

        absent_days=Count(
            'attendance_records',
            filter=Q(
                attendance_records__date__range=(
                    start_date,
                    end_date
                ),
                attendance_records__status='ABSENT'
            )
        ),

        late_days=Count(
            'attendance_records',
            filter=Q(
                attendance_records__date__range=(
                    start_date,
                    end_date
                ),
                attendance_records__status='LATE'
            )
        ),

        half_days=Count(
            'attendance_records',
            filter=Q(
                attendance_records__date__range=(
                    start_date,
                    end_date
                ),
                attendance_records__status='HALF_DAY'
            )
        )

    ).filter(
        total_days__gt=0
    )

    if selected_section:

        enrollments = enrollments.filter(
            section_id=selected_section
        )

    for enrollment in enrollments:

        if enrollment.total_days > 0:

            effective_present = (
                enrollment.present_days
                + enrollment.late_days
                + (enrollment.half_days * 0.5)
            )

            enrollment.attendance_percentage = round(
                (effective_present / enrollment.total_days) * 100,
                2
            )

        else:
            enrollment.attendance_percentage = 0

    return render(
        request,
        'academics/monthly_attendance_report.html',
        {
            'sections': sections,
            'enrollments': enrollments,
            'selected_month': selected_month,
            'selected_section': selected_section,
        }
    )


# =====================================================
# TEACHER SUBJECT ASSIGNMENT
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def teacher_assignment_list(request):

    assignments = TeacherSubjectAssignment.objects.select_related(
        'teacher__user',
        'class_subject__subject',
        'class_subject__school_class',
        'section',
        'academic_year',
    ).order_by('teacher__employee_id')

    return render(
        request,
        'academics/teacher_assignment_list.html',
        {'assignments': assignments}
    )


@login_required
@user_passes_test(is_school_admin)
def teacher_assignment_create(request):

    if request.method == 'POST':

        form = TeacherSubjectAssignmentForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Teacher subject assignment created successfully.'
            )

            return redirect('teacher_assignment_list')

    else:
        form = TeacherSubjectAssignmentForm()

    return render(
        request,
        'academics/teacher_assignment_form.html',
        {'form': form}
    )


# =====================================================
# TIMETABLE MANAGEMENT
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def timetable_list(request):

    timetables = Timetable.objects.select_related(
        'assignment__teacher__user',
        'assignment__class_subject__subject',
        'assignment__class_subject__school_class',
        'assignment__section',
        'assignment__academic_year',
    ).order_by(
        'day',
        'period_number'
    )

    return render(
        request,
        'academics/timetable_list.html',
        {'timetables': timetables}
    )


@login_required
@user_passes_test(is_school_admin)
def timetable_create(request):

    if request.method == 'POST':

        form = TimetableForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Timetable created successfully!'
            )

            return redirect('timetable_list')

    else:
        form = TimetableForm()

    return render(
        request,
        'academics/timetable_form.html',
        {'form': form}
    )


@login_required
@user_passes_test(is_school_admin)
def timetable_edit(request, pk):

    timetable = get_object_or_404(
        Timetable,
        pk=pk,
        is_active=True
    )

    if request.method == 'POST':

        form = TimetableForm(
            request.POST,
            instance=timetable
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Timetable updated successfully!'
            )

            return redirect('timetable_list')

    else:
        form = TimetableForm(instance=timetable)

    return render(
        request,
        'academics/timetable_form.html',
        {
            'form': form,
            'timetable': timetable,
        }
    )


@login_required
@user_passes_test(is_school_admin)
def timetable_deactivate(request, pk):

    timetable = get_object_or_404(
        Timetable,
        pk=pk,
        is_active=True
    )

    if request.method == 'POST':

        timetable.is_active = False

        timetable.save(
            update_fields=['is_active']
        )

        messages.success(
            request,
            'Timetable cancelled successfully!'
        )

        return redirect('timetable_list')

    return render(
        request,
        'academics/timetable_deactivate.html',
        {'timetable': timetable}
    )


# =====================================================
# WEEKLY TIMETABLE
# STAFF HAS READ-ONLY ACCESS
# =====================================================

@login_required
@user_passes_test(can_view_staff_reports)
def weekly_timetable(request):

    sections = Section.objects.select_related(
        'school_class',
        'academic_year'
    ).all()

    selected_section_id = request.GET.get('section')

    selected_section = None
    timetable_data = {}

    if selected_section_id:

        selected_section = get_object_or_404(
            Section,
            pk=selected_section_id
        )

        entries = Timetable.objects.filter(
            assignment__section=selected_section,
            assignment__academic_year=selected_section.academic_year,
            is_active=True
        ).select_related(
            'assignment__teacher__user',
            'assignment__class_subject__subject'
        ).order_by('period_number')

        for entry in entries:

            timetable_data.setdefault(
                entry.day,
                {}
            )

            timetable_data[entry.day][entry.period_number] = entry

    return render(
        request,
        'academics/weekly_timetable.html',
        {
            'sections': sections,
            'selected_section': selected_section,
            'timetable_data': timetable_data,
            'days': Timetable.DAY_CHOICES,
            'periods': range(1, 9),
        }
    )


# =====================================================
# EXAM MARKS ENTRY
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def exam_marks_entry(request):

    if request.method == 'POST':

        form = ExamResultForm(request.POST)

        if form.is_valid():

            result = form.save(commit=False)

            result.full_clean()
            result.save()

            messages.success(
                request,
                'Student marks successfully saved!'
            )

            return redirect('exam_marks_entry')

    else:
        form = ExamResultForm()

    return render(
        request,
        'academics/exam_marks_entry.html',
        {'form': form}
    )


# =====================================================
# EXAM RESULT REPORT
# =====================================================

@login_required
@user_passes_test(is_school_admin)
def exam_result_report(request):

    results = ExamResult.objects.select_related(
        'enrollment__student',
        'exam_schedule__exam',
        'exam_schedule__subject',
        'exam_schedule__section'
    ).order_by(
        'enrollment__roll_number'
    )

    selected_exam = request.GET.get('exam')

    if selected_exam:

        results = results.filter(
            exam_schedule__exam_id=selected_exam
        )

    exams = Exam.objects.all().order_by(
        '-start_date'
    )

    context = {
        'results': results,
        'exams': exams,
        'selected_exam': selected_exam,
    }

    return render(
        request,
        'academics/exam_result_report.html',
        context
    )


# =====================================================
# STUDENT EXAM RESULTS
# =====================================================

@login_required
def student_exam_results(request):

    if request.user.role != 'STUDENT':

        messages.error(
            request,
            'You are not authorized to view student results.'
        )

        return redirect('dashboard')

    results = ExamResult.objects.filter(
        enrollment__student__user=request.user
    ).select_related(
        'enrollment__student',
        'exam_schedule__exam',
        'exam_schedule__subject',
        'exam_schedule__section'
    ).order_by(
        '-exam_schedule__exam__start_date'
    )

    return render(
        request,
        'academics/student_exam_results.html',
        {'results': results}
    )


# =====================================================
# STUDENT REPORT CARD
# =====================================================

@login_required
def student_report_card(request, student_id, exam_id):

    student = get_object_or_404(
        Student,
        id=student_id
    )

    if (
        request.user.role == 'STUDENT'
        and not request.user.is_superuser
        and student.user_id != request.user.id
    ):

        messages.error(
            request,
            'You are not authorized.'
        )

        return redirect('dashboard')

    if not (
        request.user.is_superuser
        or request.user.role in ['ADMIN', 'PRINCIPAL', 'STUDENT']
    ):

        messages.error(
            request,
            'You are not authorized.'
        )

        return redirect('dashboard')

    results = ExamResult.objects.filter(
        enrollment__student=student,
        exam_schedule__exam_id=exam_id
    ).select_related(
        'exam_schedule__exam',
        'exam_schedule__subject'
    ).order_by(
        'exam_schedule__subject__name'
    )

    if not results.exists():

        messages.error(
            request,
            'No results found for this exam.'
        )

        return redirect('dashboard')

    total_marks = sum(
        result.exam_schedule.max_marks
        for result in results
    )

    obtained_marks = sum(
        result.obtained_marks
        for result in results
    )

    percentage = (
        round(
            float(obtained_marks) / total_marks * 100,
            2
        )
        if total_marks else 0
    )

    overall_status = (
        'PASS'
        if all(
            result.result_status == 'PASS'
            for result in results
        )
        else 'FAIL'
    )

    context = {
        'student': student,
        'results': results,
        'exam': results[0].exam_schedule.exam,
        'total_marks': total_marks,
        'obtained_marks': obtained_marks,
        'percentage': percentage,
        'overall_status': overall_status,
    }

    return render(
        request,
        'academics/student_report_card.html',
        context
    )
