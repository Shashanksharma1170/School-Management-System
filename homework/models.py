
from django.db import models
from django.conf import settings


class Homework(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    # Class, section and subject
    school_class = models.ForeignKey(
        'academics.SchoolClass',
        on_delete=models.CASCADE,
        related_name='homeworks'
    )

    section = models.ForeignKey(
        'academics.Section',
        on_delete=models.CASCADE,
        related_name='homeworks'
    )

    subject = models.ForeignKey(
        'academics.Subject',
        on_delete=models.PROTECT,
        related_name='homeworks'
    )

    # Teacher who created homework
    assigned_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='assigned_homeworks'
    )

    attachment = models.FileField(
        upload_to='homework/attachments/',
        blank=True,
        null=True
    )

    assigned_date = models.DateField(auto_now_add=True)

    due_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title


class HomeworkSubmission(models.Model):

    STATUS_CHOICES = [
        ('SUBMITTED', 'Submitted'),
        ('CHECKED', 'Checked'),
        ('LATE', 'Late'),
    ]

    homework = models.ForeignKey(
        Homework,
        on_delete=models.CASCADE,
        related_name='submissions'
    )

    student = models.ForeignKey(
        'academics.StudentEnrollment',
        on_delete=models.CASCADE,
        related_name='homework_submissions'
    )

    submission_text = models.TextField(blank=True)

    attachment = models.FileField(
        upload_to='homework/submissions/',
        blank=True,
        null=True
    )

    submitted_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='SUBMITTED'
    )

    marks_obtained = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True
    )

    feedback = models.TextField(blank=True)

    checked_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='checked_homework_submissions'
    )

    checked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-submitted_at']

        constraints = [
            models.UniqueConstraint(
                fields=['homework', 'student'],
                name='unique_homework_student_submission'
            )
        ]

    def __str__(self):
        return f"{self.student} - {self.homework.title}"
