
from django.db import models
from django.conf import settings
from django.utils import timezone


class Notice(models.Model):

    AUDIENCE_CHOICES = [
        ('ALL', 'Everyone'),
        ('TEACHERS', 'Teachers'),
        ('STUDENTS', 'Students'),
        ('PARENTS', 'Parents'),
        ('STAFF', 'Staff'),
    ]

    title = models.CharField(max_length=200)

    description = models.TextField()

    audience = models.CharField(
        max_length=20,
        choices=AUDIENCE_CHOICES,
        default='ALL'
    )

    attachment = models.FileField(
        upload_to='notices/attachments/',
        blank=True,
        null=True
    )

    published_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='published_notices'
    )

    published_date = models.DateTimeField(auto_now_add=True)

    expiry_date = models.DateField(
        blank=True,
        null=True
    )

    is_active = models.BooleanField(default=True)

    is_pinned = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_pinned', '-published_date']

    def __str__(self):
        return self.title

    @property
    def is_expired(self):
        return (
            self.expiry_date is not None
            and self.expiry_date < timezone.localdate()
        )
