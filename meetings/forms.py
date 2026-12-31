
# from django import forms
# from django.utils import timezone

# from .models import Meeting
# from students.models import Student
# from teachers.models import Teacher


# class MeetingBookingForm(forms.ModelForm):

#     class Meta:
#         model = Meeting

#         fields = [
#             'student',
#             'teacher',
#             'meeting_date',
#             'start_time',
#             'end_time',
#             'meeting_mode',
#             'purpose',
#         ]

#         widgets = {
#             'student': forms.Select(attrs={
#                 'class': 'form-control'
#             }),

#             'teacher': forms.Select(attrs={
#                 'class': 'form-control'
#             }),

#             'meeting_date': forms.DateInput(attrs={
#                 'type': 'date',
#                 'class': 'form-control'
#             }),

#             'start_time': forms.TimeInput(attrs={
#                 'type': 'time',
#                 'class': 'form-control'
#             }),

#             'end_time': forms.TimeInput(attrs={
#                 'type': 'time',
#                 'class': 'form-control'
#             }),

#             'meeting_mode': forms.Select(attrs={
#                 'class': 'form-control'
#             }),

#             'purpose': forms.Textarea(attrs={
#                 'class': 'form-control',
#                 'rows': 4,
#                 'placeholder': 'Enter the reason for meeting'
#             }),
#         }

#     def __init__(self, *args, parent=None, **kwargs):
#         super().__init__(*args, **kwargs)

#         if parent:
#             self.fields['student'].queryset = Student.objects.filter(
#                 parent_relationships__parent=parent,
#                 status='ACTIVE'
#             ).distinct()
#         else:
#             self.fields['student'].queryset = Student.objects.none()

#         self.fields['teacher'].queryset = Teacher.objects.filter(
#             status='ACTIVE'
#         ).select_related('user')

#     def clean_meeting_date(self):
#         meeting_date = self.cleaned_data['meeting_date']

#         if meeting_date < timezone.localdate():
#             raise forms.ValidationError(
#                 "Meeting date cannot be in the past."
#             )

#         return meeting_date

#     def clean(self):
#         cleaned_data = super().clean()

#         start_time = cleaned_data.get('start_time')
#         end_time = cleaned_data.get('end_time')

#         if start_time and end_time and end_time <= start_time:
#             self.add_error(
#                 'end_time',
#                 "End time must be later than start time."
#             )

#         return cleaned_data



from django import forms
from django.utils import timezone

from .models import Meeting
from students.models import Student
from teachers.models import Teacher


class MeetingBookingForm(forms.ModelForm):

    class Meta:
        model = Meeting
        fields = [
            'student',
            'teacher',
            'meeting_date',
            'start_time',
            'end_time',
            'meeting_mode',
            'purpose',
        ]

        widgets = {
            'student': forms.Select(attrs={'class': 'form-control'}),
            'teacher': forms.Select(attrs={'class': 'form-control'}),
            'meeting_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'start_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'end_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'meeting_mode': forms.Select(attrs={'class': 'form-control'}),
            'purpose': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter the reason for meeting'
            }),
        }

    def __init__(self, *args, parent=None, **kwargs):
        super().__init__(*args, **kwargs)

        if parent:
            self.fields['student'].queryset = Student.objects.filter(
                parent_relationships__parent=parent,
                status='ACTIVE'
            ).distinct()
        else:
            self.fields['student'].queryset = Student.objects.none()

        self.fields['teacher'].queryset = Teacher.objects.filter(
            status='ACTIVE'
        ).select_related('user')

    def clean_meeting_date(self):
        meeting_date = self.cleaned_data['meeting_date']

        if meeting_date < timezone.localdate():
            raise forms.ValidationError(
                "Meeting date cannot be in the past."
            )

        return meeting_date

    def clean(self):
        cleaned_data = super().clean()

        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')

        if start_time and end_time and end_time <= start_time:
            self.add_error(
                'end_time',
                "End time must be later than start time."
            )

        return cleaned_data


class MeetingRescheduleForm(forms.ModelForm):

    class Meta:
        model = Meeting
        fields = [
            'meeting_date',
            'start_time',
            'end_time',
            'meeting_mode',
        ]

        widgets = {
            'meeting_date': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-control'
            }),
            'start_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'end_time': forms.TimeInput(attrs={
                'type': 'time',
                'class': 'form-control'
            }),
            'meeting_mode': forms.Select(attrs={
                'class': 'form-control'
            }),
        }

    def clean_meeting_date(self):
        meeting_date = self.cleaned_data['meeting_date']

        if meeting_date < timezone.localdate():
            raise forms.ValidationError(
                "Meeting date cannot be in the past."
            )

        return meeting_date

    def clean(self):
        cleaned_data = super().clean()

        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')

        if start_time and end_time and end_time <= start_time:
            self.add_error(
                'end_time',
                "End time must be later than start time."
            )

        return cleaned_data
