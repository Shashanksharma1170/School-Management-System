from django.db import models
from students.models import Student


class AcademicYear(models.Model):

    name = models.CharField(
        max_length=20,
        unique=True
    )

    start_date = models.DateField()

    end_date = models.DateField()

    is_current = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.name

    def clean(self):

        from django.core.exceptions import ValidationError

        if self.start_date and self.end_date:
            if self.start_date >= self.end_date:
                raise ValidationError(
                    "End date must be after start date."
                )


class SchoolClass(models.Model):

    name = models.CharField(
        max_length=50,
        unique=True
    )

    numeric_order = models.PositiveIntegerField(
        unique=True
    )

    def __str__(self):
        return self.name


class Section(models.Model):

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.PROTECT,
        related_name='sections'
    )

    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.PROTECT,
        related_name='sections'
    )

    name = models.CharField(
        max_length=10
    )

    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=[
                    'academic_year',
                    'school_class',
                    'name'
                ],
                name='unique_section_per_class_year'
            )
        ]

    def __str__(self):
        return f"{self.school_class} - {self.name}"


class Subject(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    code = models.CharField(
        max_length=20,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.name


class ClassSubject(models.Model):

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.PROTECT
    )

    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.PROTECT
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.PROTECT
    )

    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=[
                    'academic_year',
                    'school_class',
                    'subject'
                ],
                name='unique_subject_per_class_year'
            )
        ]

    def __str__(self):
        return f"{self.school_class} - {self.subject}"


class StudentEnrollment(models.Model):

    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
        ('TRANSFERRED', 'Transferred'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.PROTECT,
        related_name='enrollments'
    )

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.PROTECT,
        related_name='enrollments'
    )

    section = models.ForeignKey(
        Section,
        on_delete=models.PROTECT,
        related_name='enrollments'
    )

    roll_number = models.PositiveIntegerField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    enrollment_date = models.DateField(
        auto_now_add=True
    )

    class Meta:

        constraints = [
            models.UniqueConstraint(
                fields=['student', 'academic_year'],
                name='unique_student_enrollment_per_year'
            ),
            models.UniqueConstraint(
                fields=['section', 'roll_number'],
                name='unique_roll_number_per_section'
            )
        ]

    def __str__(self):
        return (
            f"{self.student} - "
            f"{self.academic_year} - "
            f"{self.section}"
        )



from django.conf import settings
from django.db import models
from django.core.exceptions import ValidationError


class Attendance(models.Model):

    # Attendance status choices.
    STATUS_CHOICES = [
        ('PRESENT', 'Present'),
        ('ABSENT', 'Absent'),
        ('LATE', 'Late'),
        ('HALF_DAY', 'Half Day'),
    ]

    # Student ka enrollment record.
    # Isse academic year aur section ka connection milega.
    enrollment = models.ForeignKey(
        'academics.StudentEnrollment',
        on_delete=models.PROTECT,
        related_name='attendance_records'
    )

    # Attendance kis date ki hai.
    date = models.DateField()

    # Student ki attendance status.
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='PRESENT'
    )

    # Optional remarks.
    remarks = models.CharField(
        max_length=255,
        blank=True
    )

    # Kis user ne attendance mark ki.
    marked_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='marked_attendance_records'
    )

    # Attendance record create hone ka time.
    created_at = models.DateTimeField(auto_now_add=True)

    # Attendance record update hone ka time.
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:

        # Ek enrollment ki ek date par sirf ek attendance.
        constraints = [
            models.UniqueConstraint(
                fields=['enrollment', 'date'],
                name='unique_student_attendance_per_day'
            )
        ]

        # Latest attendance sabse pehle show hogi.
        ordering = ['-date', 'enrollment__roll_number']

    def __str__(self):

        return (
            f"{self.enrollment.student} - "
            f"{self.date} - {self.status}"
        )



class TeacherSubjectAssignment(models.Model):

    teacher = models.ForeignKey(
        'teachers.Teacher',
        on_delete=models.PROTECT,
        related_name='subject_assignments'
    )

    class_subject = models.ForeignKey(
        'academics.ClassSubject',
        on_delete=models.PROTECT,
        related_name='teacher_assignments'
    )

    section = models.ForeignKey(
        'academics.Section',
        on_delete=models.PROTECT,
        related_name='teacher_assignments'
    )

    academic_year = models.ForeignKey(
        'academics.AcademicYear',
        on_delete=models.PROTECT,
        related_name='teacher_assignments'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=[
                    'teacher',
                    'class_subject',
                    'section',
                    'academic_year'
                ],
                name='unique_teacher_subject_assignment'
            )
        ]

    def __str__(self):
        return (
            f"{self.teacher} - "
            f"{self.class_subject.subject} - "
            f"{self.section}"
        )




class Timetable(models.Model):
    is_active = models.BooleanField(default=True)

    DAY_CHOICES = [
        ('MONDAY', 'Monday'),
        ('TUESDAY', 'Tuesday'),
        ('WEDNESDAY', 'Wednesday'),
        ('THURSDAY', 'Thursday'),
        ('FRIDAY', 'Friday'),
        ('SATURDAY', 'Saturday'),
    ]

    assignment = models.ForeignKey(
        'academics.TeacherSubjectAssignment',
        on_delete=models.PROTECT,
        related_name='timetable_entries'
    )

    day = models.CharField(
        max_length=10,
        choices=DAY_CHOICES
    )

    period_number = models.PositiveSmallIntegerField()

    start_time = models.TimeField()
    end_time = models.TimeField()

    room_number = models.CharField(
        max_length=30,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['day', 'period_number']

        constraints = [
            models.UniqueConstraint(
                fields=['assignment', 'day', 'period_number'],
                name='unique_assignment_period'
            )
        ]

    def __str__(self):
        return (
            f"{self.assignment} - "
            f"{self.day} - Period {self.period_number}"
        )



class Exam(models.Model):

    EXAM_TYPE_CHOICES = [
        ('UNIT_TEST', 'Unit Test'),
        ('HALF_YEARLY', 'Half Yearly'),
        ('ANNUAL', 'Annual'),
        ('PRACTICAL', 'Practical'),
        ('OTHER', 'Other'),
    ]

    academic_year = models.ForeignKey(
        AcademicYear,
        on_delete=models.PROTECT,
        related_name='exams'
    )

    school_class = models.ForeignKey(
        SchoolClass,
        on_delete=models.PROTECT,
        related_name='exams'
    )

    name = models.CharField(max_length=100)

    exam_type = models.CharField(
        max_length=20,
        choices=EXAM_TYPE_CHOICES,
        default='UNIT_TEST'
    )

    start_date = models.DateField()

    end_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-start_date']

    def __str__(self):
        return f"{self.name} - {self.school_class}"



class ExamSchedule(models.Model):

    exam = models.ForeignKey(
        Exam,
        on_delete=models.CASCADE,
        related_name='schedules'
    )

    subject = models.ForeignKey(
        Subject,
        on_delete=models.PROTECT,
        related_name='exam_schedules'
    )

    section = models.ForeignKey(
        Section,
        on_delete=models.PROTECT,
        related_name='exam_schedules'
    )

    exam_date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField()

    max_marks = models.PositiveIntegerField(default=100)

    passing_marks = models.PositiveIntegerField(default=33)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['exam_date', 'start_time']

        constraints = [
            models.UniqueConstraint(
                fields=['exam', 'subject', 'section'],
                name='unique_exam_subject_section'
            )
        ]

    def __str__(self):
        return f"{self.exam} - {self.subject} - {self.section}"

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.start_time and self.end_time:
            if self.start_time >= self.end_time:
                raise ValidationError(
                    "End time must be after start time."
                )

        if self.max_marks and self.passing_marks > self.max_marks:
            raise ValidationError(
                "Passing marks cannot exceed maximum marks."
            )

        if self.exam and self.exam_date:
            if not (self.exam.start_date <= self.exam_date <= self.exam.end_date):
                raise ValidationError(
                    "Exam date must be within the exam start and end dates."
                )

        if self.exam and self.section:
            if (
                self.exam.academic_year_id != self.section.academic_year_id
                or self.exam.school_class_id != self.section.school_class_id
            ):
                raise ValidationError(
                    "Selected section must belong to the exam's class and academic year."
                )




class ExamResult(models.Model):

    RESULT_CHOICES = [
        ('PASS', 'Pass'),
        ('FAIL', 'Fail'),
    ]

    enrollment = models.ForeignKey(
        StudentEnrollment,
        on_delete=models.PROTECT,
        related_name='exam_results'
    )

    exam_schedule = models.ForeignKey(
        ExamSchedule,
        on_delete=models.CASCADE,
        related_name='results'
    )

    obtained_marks = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    remarks = models.CharField(
        max_length=255,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['enrollment', 'exam_schedule'],
                name='unique_student_exam_result'
            )
        ]

    @property
    def percentage(self):
        if self.exam_schedule.max_marks > 0:
            return round(
                (float(self.obtained_marks) / self.exam_schedule.max_marks) * 100,
                2
            )
        return 0

    @property
    def result_status(self):
        if self.obtained_marks >= self.exam_schedule.passing_marks:
            return 'PASS'
        return 'FAIL'

    @property
    def grade(self):
        percentage = self.percentage

        if percentage >= 90:
            return 'A+'
        elif percentage >= 80:
            return 'A'
        elif percentage >= 70:
            return 'B'
        elif percentage >= 60:
            return 'C'
        elif percentage >= 50:
            return 'D'
        elif percentage >= 33:
            return 'E'
        return 'F'

    def clean(self):
        from django.core.exceptions import ValidationError

        if self.obtained_marks is not None:
            if self.obtained_marks < 0:
                raise ValidationError("Marks cannot be negative.")

            if self.exam_schedule_id:
                if self.obtained_marks > self.exam_schedule.max_marks:
                    raise ValidationError(
                        "Obtained marks cannot exceed maximum marks."
                    )

        if self.enrollment_id and self.exam_schedule_id:
            enrollment = self.enrollment
            schedule = self.exam_schedule

            if enrollment.section_id != schedule.section_id:
                raise ValidationError(
                    "Student does not belong to this exam section."
                )

            if enrollment.academic_year_id != schedule.exam.academic_year_id:
                raise ValidationError(
                    "Student enrollment academic year does not match the exam."
                )

            if enrollment.section.school_class_id != schedule.exam.school_class_id:
                raise ValidationError(
                    "Student class does not match the exam class."
                )

    def __str__(self):
        return (
            f"{self.enrollment.student} - "
            f"{self.exam_schedule.exam.name} - "
            f"{self.exam_schedule.subject.name}"
        )
