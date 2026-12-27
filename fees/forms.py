
from django import forms
from .models import FeeStructure
from .models import FeeStructure, StudentFee
from .models import FeeStructure, StudentFee, FeePayment

class FeeStructureForm(forms.ModelForm):

    class Meta:
        model = FeeStructure
        fields = [
            'academic_year',
            'school_class',
            'name',
            'amount',
            'due_date',
        ]

        widgets = {
            'academic_year': forms.Select(attrs={
                'class': 'form-control'
            }),
            'school_class': forms.Select(attrs={
                'class': 'form-control'
            }),
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Example: Annual Fee'
            }),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter fee amount',
                'min': '0.01',
                'step': '0.01'
            }),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }




class StudentFeeForm(forms.ModelForm):

    class Meta:
        model = StudentFee
        fields = [
            'enrollment',
            'fee_structure',
            'discount_amount',
            'due_date',
        ]

        widgets = {
            'enrollment': forms.Select(attrs={
                'class': 'form-control'
            }),
            'fee_structure': forms.Select(attrs={
                'class': 'form-control'
            }),
            'discount_amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter discount amount',
                'min': '0',
                'step': '0.01'
            }),
            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }




class FeePaymentForm(forms.ModelForm):

    class Meta:
        model = FeePayment
        fields = [
            'student_fee',
            'amount',
            'payment_date',
            'payment_method',
            'transaction_id',
            'remarks',
        ]

        widgets = {
            'student_fee': forms.Select(attrs={
                'class': 'form-control'
            }),
            'amount': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter payment amount',
                'min': '0.01',
                'step': '0.01'
            }),
            'payment_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'payment_method': forms.Select(attrs={
                'class': 'form-control'
            }),
            'transaction_id': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter transaction ID (if applicable)'
            }),
            'remarks': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Optional remarks'
            }),
        }
