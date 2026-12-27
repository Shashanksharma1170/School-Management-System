
from django import forms
from .models import AcademicYear


class AcademicYearForm(forms.ModelForm):

    class Meta:

        model = AcademicYear

        fields = [
            'name',
            'start_date',
            'end_date',
            'is_current',
        ]

        widgets = {

            'name': forms.TextInput(attrs={
                'placeholder': 'Example: 2026-2027'
            }),

            'start_date': forms.DateInput(attrs={
                'type': 'date'
            }),

            'end_date': forms.DateInput(attrs={
                'type': 'date'
            }),

        }

    def clean(self):

        cleaned_data = super().clean()

        start_date = cleaned_data.get('start_date')
        end_date = cleaned_data.get('end_date')

        if start_date and end_date:

            if start_date >= end_date:

                raise forms.ValidationError(
                    'End date must be after start date.'
                )

        return cleaned_data




from .models import SchoolClass


class SchoolClassForm(forms.ModelForm):

    class Meta:

        model = SchoolClass

        fields = [
            'name',
            'numeric_order',
        ]

        widgets = {

            'name': forms.TextInput(attrs={
                'placeholder': 'Example: Class 1'
            }),

            'numeric_order': forms.NumberInput(attrs={
                'placeholder': 'Example: 1',
                'min': 1
            }),

        }

    def clean_name(self):

        name = self.cleaned_data['name'].strip()

        return name

    def clean_numeric_order(self):

        numeric_order = self.cleaned_data['numeric_order']

        if numeric_order <= 0:
            raise forms.ValidationError(
                'Class order must be greater than zero.'
            )

        return numeric_order



from .models import Section, AcademicYear, SchoolClass


class SectionForm(forms.ModelForm):

    class Meta:

        model = Section

        fields = [
            'academic_year',
            'school_class',
            'name',
        ]

        widgets = {

            'name': forms.TextInput(attrs={
                'placeholder': 'Example: A'
            }),

        }

    def clean_name(self):

        name = self.cleaned_data['name'].strip().upper()

        if not name.isalpha():
            raise forms.ValidationError(
                'Section name should contain letters only.'
            )

        return name


from .models import Subject


class SubjectForm(forms.ModelForm):

    class Meta:
        model = Subject

        fields = [
            'name',
            'code',
            'description',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Example: Mathematics'
            }),

            'code': forms.TextInput(attrs={
                'placeholder': 'Example: MATH101'
            }),

            'description': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Enter subject description'
            }),
        }

    def clean_name(self):
        return self.cleaned_data['name'].strip().title()

    def clean_code(self):
        return self.cleaned_data['code'].strip().upper()



from django import forms
from django.core.exceptions import ValidationError
from students.models import Student
from .models import StudentEnrollment, Section


class StudentEnrollmentForm(forms.ModelForm):

    class Meta:
        model = StudentEnrollment
        fields = ['student', 'section', 'roll_number', 'status']

        widgets = {
            'student': forms.Select(),
            'section': forms.Select(),
            'roll_number': forms.NumberInput(attrs={
                'placeholder': 'Enter roll number'
            }),
            'status': forms.Select(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Students aur sections ko readable order mein show karna.
        self.fields['student'].queryset = Student.objects.order_by(
            'first_name', 'last_name'
        )

        self.fields['section'].queryset = Section.objects.select_related(
            'academic_year', 'school_class'
        ).order_by(
            '-academic_year__start_date',
            'school_class__numeric_order',
            'name'
        )

    def clean(self):
        cleaned_data = super().clean()

        student = cleaned_data.get('student')
        section = cleaned_data.get('section')
        roll_number = cleaned_data.get('roll_number')

        if not student or not section:
            return cleaned_data

        # Academic year section se automatically milega.
        academic_year = section.academic_year

        # Ek student ka same academic year mein
        # duplicate enrollment nahi hona chahiye.
        existing_enrollment = StudentEnrollment.objects.filter(
            student=student,
            academic_year=academic_year
        )

        # Edit karte waqt current record ko exclude karo.
        if self.instance.pk:
            existing_enrollment = existing_enrollment.exclude(
                pk=self.instance.pk
            )

        if existing_enrollment.exists():
            raise ValidationError(
                'This student is already enrolled in this academic year.'
            )

        # Ek section mein roll number duplicate nahi hona chahiye.
        if roll_number is not None:
            existing_roll = StudentEnrollment.objects.filter(
                section=section,
                roll_number=roll_number
            )

            if self.instance.pk:
                existing_roll = existing_roll.exclude(
                    pk=self.instance.pk
                )

            if existing_roll.exists():
                raise ValidationError(
                    'This roll number is already assigned in this section.'
                )

        return cleaned_data

    def save(self, commit=True):

        enrollment = super().save(commit=False)

        # Section se academic year automatically assign hoga.
        enrollment.academic_year = enrollment.section.academic_year

        if commit:
            enrollment.save()

        return enrollment



from django import forms
from .models import Section


class AttendanceSessionForm(forms.Form):

    # Teacher kis section ki attendance mark karega.
    section = forms.ModelChoiceField(
        queryset=Section.objects.select_related(
            'academic_year',
            'school_class'
        ).order_by(
            '-academic_year__start_date',
            'school_class__numeric_order',
            'name'
        ),
        empty_label="Select Class and Section"
    )

    # Attendance ki date.
    date = forms.DateField(
        widget=forms.DateInput(attrs={
            'type': 'date'
        })
    )



from django import forms
from .models import TeacherSubjectAssignment
from teachers.models import Teacher


class TeacherSubjectAssignmentForm(forms.ModelForm):

    class Meta:
        model = TeacherSubjectAssignment
        fields = [
            'teacher',
            'class_subject',
            'section',
            'academic_year',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['teacher'].queryset = Teacher.objects.filter(
            status='ACTIVE'
        )

    def clean(self):
        cleaned_data = super().clean()

        class_subject = cleaned_data.get('class_subject')
        section = cleaned_data.get('section')
        academic_year = cleaned_data.get('academic_year')

        if class_subject and section and academic_year:

            if class_subject.academic_year_id != academic_year.id:
                raise forms.ValidationError(
                    "Subject ka academic year selected year se match nahi karta."
                )

            if section.academic_year_id != academic_year.id:
                raise forms.ValidationError(
                    "Section ka academic year selected year se match nahi karta."
                )

            if class_subject.school_class_id != section.school_class_id:
                raise forms.ValidationError(
                    "Selected subject aur section ki class match nahi karti."
                )

        return cleaned_data


from .models import TeacherSubjectAssignment, Timetable

class TimetableForm(forms.ModelForm):

    class Meta:
        model = Timetable
        fields = [
            'assignment',
            'day',
            'period_number',
            'start_time',
            'end_time',
            'room_number',
        ]

        widgets = {
            'start_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),
            'end_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        assignment = cleaned_data.get('assignment')
        day = cleaned_data.get('day')
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')

        if start_time and end_time and start_time >= end_time:
            raise forms.ValidationError(
                "End time must be later than start time."
            )

        if assignment and day and start_time and end_time:

            conflicts = Timetable.objects.filter(
                day=day,
                start_time__lt=end_time,
                end_time__gt=start_time,
            )

            if self.instance.pk:
                conflicts = conflicts.exclude(pk=self.instance.pk)

            for existing in conflicts.select_related(
                'assignment__teacher',
                'assignment__section'
            ):

                # Same section cannot have two classes at the same time.
                if existing.assignment.section_id == assignment.section_id:
                    raise forms.ValidationError(
                        "This section already has a class at this time."
                    )

                # Same teacher cannot teach two classes at the same time.
                if existing.assignment.teacher_id == assignment.teacher_id:
                    raise forms.ValidationError(
                        "This teacher already has a class at this time."
                    )

        return cleaned_data





from django import forms
from .models import ExamResult


class ExamResultForm(forms.ModelForm):

    class Meta:
        model = ExamResult
        fields = [
            'enrollment',
            'exam_schedule',
            'obtained_marks',
            'remarks',
        ]

        widgets = {
            'enrollment': forms.Select(
                attrs={'class': 'form-control'}
            ),

            'exam_schedule': forms.Select(
                attrs={'class': 'form-control'}
            ),

            'obtained_marks': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.01',
                    'min': '0',
                    'placeholder': 'Enter obtained marks'
                }
            ),

            'remarks': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Optional remarks'
                }
            ),
        }

    def clean(self):
        cleaned_data = super().clean()

        enrollment = cleaned_data.get('enrollment')
        exam_schedule = cleaned_data.get('exam_schedule')
        obtained_marks = cleaned_data.get('obtained_marks')

        if enrollment and exam_schedule:

            if enrollment.section_id != exam_schedule.section_id:
                raise forms.ValidationError(
                    'Student does not belong to this exam section.'
                )

            if enrollment.academic_year_id != exam_schedule.exam.academic_year_id:
                raise forms.ValidationError(
                    'Student academic year does not match the exam.'
                )

            if enrollment.section.school_class_id != exam_schedule.exam.school_class_id:
                raise forms.ValidationError(
                    'Student class does not match the exam.'
                )

            if obtained_marks is not None:
                if obtained_marks > exam_schedule.max_marks:
                    self.add_error(
                        'obtained_marks',
                        'Obtained marks cannot exceed maximum marks.'
                    )

        return cleaned_data
