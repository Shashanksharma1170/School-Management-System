from django import forms
from .models import Expense


class ExpenseForm(forms.ModelForm):

    class Meta:
        model = Expense

        fields = [
            'title',
            'category',
            'amount',
            'expense_date',
            'vendor_name',
            'payment_method',
            'payment_status',
            'invoice_number',
            'description',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter expense title'
            }),

            'category': forms.Select(attrs={
                'class': 'form-control'
            }),

            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter amount',
                'min': '0.01',
                'step': '0.01'
            }),

            'expense_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'vendor_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter vendor name'
            }),

            'payment_method': forms.Select(attrs={
                'class': 'form-control'
            }),

            'payment_status': forms.Select(attrs={
                'class': 'form-control'
            }),

            'invoice_number': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter invoice number'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter expense details'
            }),
        }