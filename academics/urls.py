
# from django.urls import path
# from . import views

# urlpatterns = [

#     path(
#         'academic-years/',
#         views.academic_year_list,
#         name='academic_year_list'
#     ),

#     path(
#         'academic-years/create/',
#         views.academic_year_create,
#         name='academic_year_create'
#     ),

#     path(
#         'academic-years/edit/<int:pk>/',
#         views.academic_year_edit,
#         name='academic_year_edit'
#     ),


#     path(
#     'classes/',
#     views.school_class_list,
#     name='school_class_list'
# ),

# path(
#     'classes/create/',
#     views.school_class_create,
#     name='school_class_create'
# ),

# path(
#     'classes/edit/<int:pk>/',
#     views.school_class_edit,
#     name='school_class_edit'
# ),


# path(
#     'sections/',
#     views.section_list,
#     name='section_list'
# ),

# path(
#     'sections/create/',
#     views.section_create,
#     name='section_create'
# ),

# path(
#     'sections/edit/<int:pk>/',
#     views.section_edit,
#     name='section_edit'
# ),

# path(
#     'subjects/',
#     views.subject_list,
#     name='subject_list'
# ),

# path(
#     'subjects/create/',
#     views.subject_create,
#     name='subject_create'
# ),

# path(
#     'subjects/edit/<int:pk>/',
#     views.subject_edit,
#     name='subject_edit'
# ),



# path(
#     'enrollments/',
#     views.enrollment_list,
#     name='enrollment_list'
# ),

# path(
#     'enrollments/create/',
#     views.enrollment_create,
#     name='enrollment_create'
# ),

# path(
#     'enrollments/edit/<int:pk>/',
#     views.enrollment_edit,
#     name='enrollment_edit'
# ),


# # path(
# #     'attendance/mark/',
# #     views.attendance_mark,
# #     name='attendance_mark'
# # ),



# path(
#     'attendance/mark/',
#     views.attendance_mark,
#     name='attendance_mark'
# ),




# path(
#     'attendance/report/',
#     views.attendance_report,
#     name='attendance_report'
# ),


# path(
#     'attendance/monthly-report/',
#     views.monthly_attendance_report,
#     name='monthly_attendance_report'
# ),


# path(
#     'teacher-assignments/',
#     views.teacher_assignment_list,
#     name='teacher_assignment_list'
# ),

# path(
#     'teacher-assignments/create/',
#     views.teacher_assignment_create,
#     name='teacher_assignment_create'
# ),

# path(
#     'timetable/',
#     views.timetable_list,
#     name='timetable_list'
# ),

# path(
#     'timetable/create/',
#     views.timetable_create,
#     name='timetable_create'
# ),


# path(
#     'timetable/edit/<int:pk>/',
#     views.timetable_edit,
#     name='timetable_edit'
# ),

# path(
#     'timetable/deactivate/<int:pk>/',
#     views.timetable_deactivate,
#     name='timetable_deactivate'
# ),

# path(
#     'weekly-timetable/',
#     views.weekly_timetable,
#     name='weekly_timetable'
# ),
# ]




# from django.urls import path
# from . import views

# urlpatterns = [
#     path(
#         'exam-marks-entry/',
#         views.exam_marks_entry,
#         name='exam_marks_entry'
#     ),


#     path(
#     'exam-result-report/',
#     views.exam_result_report,
#     name='exam_result_report'
# ),

# path(
#     'my-exam-results/',
#     views.student_exam_results,
#     name='student_exam_results'
# ),


# path(
#     'report-card/<int:student_id>/<int:exam_id>/',
#     views.student_report_card,
#     name='student_report_card'
# ),




# path(
#     'exam-marks-entry/',
#     views.exam_marks_entry,
#     name='exam_marks_entry'
# ),

# path(
#     'exam-result-report/',
#     views.exam_result_report,
#     name='exam_result_report'
# ),

# path(
#     'my-exam-results/',
#     views.student_exam_results,
#     name='student_exam_results'
# ),

# path(
#     'report-card/<int:student_id>/<int:exam_id>/',
#     views.student_report_card,
#     name='student_report_card'
# ),

# ]



from django.urls import path
from . import views

urlpatterns = [

    # Academic Years
    path('academic-years/', views.academic_year_list, name='academic_year_list'),
    path('academic-years/create/', views.academic_year_create, name='academic_year_create'),
    path('academic-years/edit/<int:pk>/', views.academic_year_edit, name='academic_year_edit'),

    # Classes
    path('classes/', views.school_class_list, name='school_class_list'),
    path('classes/create/', views.school_class_create, name='school_class_create'),
    path('classes/edit/<int:pk>/', views.school_class_edit, name='school_class_edit'),

    # Sections
    path('sections/', views.section_list, name='section_list'),
    path('sections/create/', views.section_create, name='section_create'),
    path('sections/edit/<int:pk>/', views.section_edit, name='section_edit'),

    # Subjects
    path('subjects/', views.subject_list, name='subject_list'),
    path('subjects/create/', views.subject_create, name='subject_create'),
    path('subjects/edit/<int:pk>/', views.subject_edit, name='subject_edit'),

    # Enrollments
    path('enrollments/', views.enrollment_list, name='enrollment_list'),
    path('enrollments/create/', views.enrollment_create, name='enrollment_create'),
    path('enrollments/edit/<int:pk>/', views.enrollment_edit, name='enrollment_edit'),

    # Attendance
    path('attendance/mark/', views.attendance_mark, name='attendance_mark'),
    path('attendance/report/', views.attendance_report, name='attendance_report'),
    path('attendance/monthly-report/', views.monthly_attendance_report, name='monthly_attendance_report'),

    # Teacher Assignments
    path('teacher-assignments/', views.teacher_assignment_list, name='teacher_assignment_list'),
    path('teacher-assignments/create/', views.teacher_assignment_create, name='teacher_assignment_create'),

    # Timetable
    path('timetable/', views.timetable_list, name='timetable_list'),
    path('timetable/create/', views.timetable_create, name='timetable_create'),
    path('timetable/edit/<int:pk>/', views.timetable_edit, name='timetable_edit'),
    path('timetable/deactivate/<int:pk>/', views.timetable_deactivate, name='timetable_deactivate'),
    path('weekly-timetable/', views.weekly_timetable, name='weekly_timetable'),

    # Examinations
    path('exam-marks-entry/', views.exam_marks_entry, name='exam_marks_entry'),
    path('exam-result-report/', views.exam_result_report, name='exam_result_report'),
    path('my-exam-results/', views.student_exam_results, name='student_exam_results'),
    path('report-card/<int:student_id>/<int:exam_id>/', views.student_report_card, name='student_report_card'),

]
