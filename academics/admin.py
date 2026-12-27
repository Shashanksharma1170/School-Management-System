from django.contrib import admin
from .models import TeacherSubjectAssignment


from .models import (
    AcademicYear,
    SchoolClass,
    Section,
    Subject,
    ClassSubject,
    StudentEnrollment,
)


admin.site.register(AcademicYear)
admin.site.register(SchoolClass)
admin.site.register(Section)
admin.site.register(Subject)
admin.site.register(ClassSubject)
admin.site.register(StudentEnrollment)




from django.contrib import admin
from .models import Attendance


@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):

    # Admin panel mein ye columns show honge.
    list_display = (
        'enrollment',
        'date',
        'status',
        'marked_by',
    )

    # Date aur status ke basis par filter.
    list_filter = (
        'date',
        'status',
    )

    # Student aur roll number se search.
    search_fields = (
        'enrollment__student__first_name',
        'enrollment__student__last_name',
        'enrollment__roll_number',
    )

    # Latest attendance pehle.
    ordering = ('-date',)


@admin.register(TeacherSubjectAssignment)
class TeacherSubjectAssignmentAdmin(admin.ModelAdmin):

    list_display = (
        'teacher',
        'class_subject',
        'section',
        'academic_year',
    )

    list_filter = (
        'academic_year',
        'section',
    )

    search_fields = (
        'teacher__employee_id',
        'teacher__user__first_name',
        'teacher__user__last_name',
        'class_subject__subject__name',
    )


from .models import Timetable
@admin.register(Timetable)
class TimetableAdmin(admin.ModelAdmin):

    list_display = (
        'assignment',
        'day',
        'period_number',
        'start_time',
        'end_time',
        'room_number',
    )

    list_filter = (
        'day',
        'period_number',
    )



from django.contrib import admin
from .models import Exam, ExamSchedule, ExamResult


@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):

    list_display = (
        'name',
        'exam_type',
        'school_class',
        'academic_year',
        'start_date',
        'end_date',
    )

    list_filter = (
        'exam_type',
        'academic_year',
        'school_class',
    )

    search_fields = (
        'name',
    )


@admin.register(ExamSchedule)
class ExamScheduleAdmin(admin.ModelAdmin):

    list_display = (
        'exam',
        'subject',
        'section',
        'exam_date',
        'start_time',
        'end_time',
        'max_marks',
        'passing_marks',
    )

    list_filter = (
        'exam',
        'exam_date',
        'section',
    )

    search_fields = (
        'exam__name',
        'subject__name',
    )


@admin.register(ExamResult)
class ExamResultAdmin(admin.ModelAdmin):

    list_display = (
        'enrollment',
        'exam_schedule',
        'obtained_marks',
        'get_grade',
        'get_status',
    )

    list_filter = (
        'exam_schedule__exam',
        'exam_schedule__subject',
    )

    search_fields = (
        'enrollment__student__first_name',
        'enrollment__student__last_name',
        'enrollment__student__admission_number',
    )

    @admin.display(description='Grade')
    def get_grade(self, obj):
        return obj.grade

    @admin.display(description='Result')
    def get_status(self, obj):
        return obj.result_status
