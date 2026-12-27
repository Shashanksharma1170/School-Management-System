

# Create your models here.

from django.db import models
from django.conf import settings
from django.core.exceptions import ValidationError
from django.db.models import Sum
from decimal import Decimal


class FeeStructure(models.Model):

    academic_year = models.ForeignKey(
        'academics.AcademicYear',
        on_delete=models.PROTECT,
        related_name='fee_structures'
    )

    school_class = models.ForeignKey(
        'academics.SchoolClass',
        on_delete=models.PROTECT,
        related_name='fee_structures'
    )

    name = models.CharField(max_length=100)

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    due_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['school_class', 'name']
        constraints = [
            models.UniqueConstraint(
                fields=['academic_year', 'school_class', 'name'],
                name='unique_class_fee_structure'
            )
        ]

    def __str__(self):
        return f"{self.school_class} - {self.name}"


class StudentFee(models.Model):

    enrollment = models.ForeignKey(
        'academics.StudentEnrollment',
        on_delete=models.PROTECT,
        related_name='fee_records'
    )

    fee_structure = models.ForeignKey(
        FeeStructure,
        on_delete=models.PROTECT,
        related_name='student_fees'
    )

    discount_amount = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00')
    )

    due_date = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['enrollment', 'fee_structure'],
                name='unique_student_fee'
            )
        ]

    def clean(self):
        if self.enrollment_id and self.fee_structure_id:
            enrollment = self.enrollment
            structure = self.fee_structure

            if enrollment.academic_year_id != structure.academic_year_id:
                raise ValidationError(
                    "Student and fee structure academic year must match."
                )

            if enrollment.section.school_class_id != structure.school_class_id:
                raise ValidationError(
                    "Fee structure class must match student class."
                )

        if self.discount_amount < 0:
            raise ValidationError("Discount cannot be negative.")

        if self.fee_structure_id and self.discount_amount > self.fee_structure.amount:
            raise ValidationError("Discount cannot exceed fee amount.")

    @property
    def total_amount(self):
        return self.fee_structure.amount - self.discount_amount

    @property
    def paid_amount(self):
        return self.payments.aggregate(
            total=Sum('amount')
        )['total'] or Decimal('0.00')

    @property
    def balance_amount(self):
        return self.total_amount - self.paid_amount

    @property
    def payment_status(self):
        if self.balance_amount <= 0:
            return 'PAID'
        elif self.paid_amount > 0:
            return 'PARTIAL'
        return 'PENDING'

    def __str__(self):
        return f"{self.enrollment.student} - {self.fee_structure.name}"


class FeePayment(models.Model):

    PAYMENT_METHOD_CHOICES = [
        ('CASH', 'Cash'),
        ('UPI', 'UPI'),
        ('CARD', 'Card'),
        ('BANK', 'Bank Transfer'),
        ('CHEQUE', 'Cheque'),
    ]

    student_fee = models.ForeignKey(
        StudentFee,
        on_delete=models.PROTECT,
        related_name='payments'
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    payment_date = models.DateField()

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES
    )

    transaction_id = models.CharField(
        max_length=100,
        blank=True
    )

    received_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='received_fee_payments'
    )

    remarks = models.CharField(max_length=255, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if self.amount is not None and self.amount <= 0:
            raise ValidationError("Payment amount must be greater than zero.")

        if self.student_fee_id and self.amount is not None:
            already_paid = self.student_fee.payments.exclude(
                pk=self.pk
            ).aggregate(total=Sum('amount'))['total'] or Decimal('0.00')

            if already_paid + self.amount > self.student_fee.total_amount:
                raise ValidationError(
                    "Payment cannot exceed the remaining fee balance."
                )

    def __str__(self):
        return f"{self.student_fee} - {self.amount}"
