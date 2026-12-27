
from django import forms
from .models import Homework


class HomeworkForm(forms.ModelForm):

    class Meta:
        model = Homework

        fields = [
            'title',
            'description',
            'school_class',
            'section',
            'subject',
            'due_date',
            'attachment',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter homework title'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Enter homework instructions'
            }),

            'school_class': forms.Select(attrs={
                'class': 'form-control'
            }),

            'section': forms.Select(attrs={
                'class': 'form-control'
            }),

            'subject': forms.Select(attrs={
                'class': 'form-control'
            }),

            'due_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),

            'attachment': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()

        school_class = cleaned_data.get('school_class')
        section = cleaned_data.get('section')

        if school_class and section:
            if section.school_class_id != school_class.id:
                raise forms.ValidationError(
                    'Selected section does not belong to this class.'
                )

        return cleaned_data




from .models import HomeworkSubmission


class HomeworkSubmissionForm(forms.ModelForm):

    class Meta:
        model = HomeworkSubmission

        fields = [
            'submission_text',
            'attachment',
        ]

        widgets = {
            'submission_text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Write your homework answer here...'
            }),

            'attachment': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()

        submission_text = cleaned_data.get('submission_text')
        attachment = cleaned_data.get('attachment')

        if not submission_text and not attachment:
            raise forms.ValidationError(
                'Please write an answer or upload a file.'
            )

        return cleaned_data




from django import forms
from .models import HomeworkSubmission


class HomeworkCheckForm(forms.ModelForm):

    class Meta:
        model = HomeworkSubmission
        fields = ['marks_obtained', 'feedback']

        widgets = {
            'marks_obtained': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter marks',
                'step': '0.01',
                'min': '0',
            }),

            'feedback': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write feedback for student...',
            }),
        }

    def clean_marks_obtained(self):
        marks = self.cleaned_data.get('marks_obtained')

        if marks is not None and marks < 0:
            raise forms.ValidationError('Marks cannot be negative.')

        return marks
