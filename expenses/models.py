from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator


class Expense(models.Model):

    CATEGORY_CHOICES = [
        ('SALARY', 'Staff Salary'),
        ('ELECTRICITY', 'Electricity Bill'),
        ('WATER', 'Water Bill'),
        ('MAINTENANCE', 'Maintenance'),
        ('STATIONERY', 'Stationery'),
        ('TRANSPORT', 'Transport'),
        ('RENT', 'Rent'),
        ('EQUIPMENT', 'Equipment'),
        ('EVENT', 'School Events'),
        ('OTHER', 'Other'),
    ]

    PAYMENT_METHOD_CHOICES = [
        ('CASH', 'Cash'),
        ('UPI', 'UPI'),
        ('CARD', 'Card'),
        ('BANK', 'Bank Transfer'),
        ('CHEQUE', 'Cheque'),
    ]

    STATUS_CHOICES = [
        ('PAID', 'Paid'),
        ('PENDING', 'Pending'),
    ]

    title = models.CharField(max_length=200)

    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        validators=[MinValueValidator(0.01)]
    )

    expense_date = models.DateField()

    vendor_name = models.CharField(
        max_length=200,
        blank=True
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        blank=True
    )

    payment_status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='PAID'
    )

    invoice_number = models.CharField(
        max_length=100,
        blank=True
    )

    description = models.TextField(blank=True)

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - ₹{self.amount}"