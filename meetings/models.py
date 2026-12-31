
from django.db import models
from students.models import Student, Parent
from teachers.models import Teacher


class Meeting(models.Model):

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
        ('CANCELLED', 'Cancelled'),
        ('COMPLETED', 'Completed'),
    ]

    MEETING_MODE_CHOICES = [
        ('IN_PERSON', 'In Person'),
        ('ONLINE', 'Online'),
    ]

    student = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='parent_teacher_meetings'
    )

    parent = models.ForeignKey(
        Parent,
        on_delete=models.CASCADE,
        related_name='meeting_bookings'
    )

    teacher = models.ForeignKey(
        Teacher,
        on_delete=models.CASCADE,
        related_name='parent_teacher_meetings'
    )

    meeting_date = models.DateField()

    start_time = models.TimeField()

    end_time = models.TimeField()

    meeting_mode = models.CharField(
        max_length=20,
        choices=MEETING_MODE_CHOICES,
        default='IN_PERSON'
    )

    purpose = models.TextField(
        help_text="Reason for requesting the meeting"
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    teacher_response = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['-meeting_date', 'start_time']

    def __str__(self):
        return (
            f"{self.student.first_name} - "
            f"{self.teacher.user.username} - "
            f"{self.meeting_date}"
        )