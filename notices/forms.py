
from django import forms
from .models import Notice


class NoticeForm(forms.ModelForm):

    class Meta:
        model = Notice

        fields = [
            'title',
            'description',
            'audience',
            'attachment',
            'expiry_date',
            'is_active',
            'is_pinned',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter notice title'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Write notice details here...'
            }),

            'audience': forms.Select(attrs={
                'class': 'form-control'
            }),

            'attachment': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'expiry_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),

            'is_pinned': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
