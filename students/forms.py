
from django import forms
from django.contrib.auth import get_user_model
from .models import Student

User = get_user_model()


class StudentAdmissionForm(forms.ModelForm):

    email = forms.EmailField(
        required=True,
        label="Student Email"
    )

    class Meta:
        model = Student

        fields = [
            'admission_number',
            'first_name',
            'last_name',
            'date_of_birth',
            'gender',
            'admission_date',
            'profile_picture',
            'address',
            'status',
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'admission_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'address': forms.Textarea(
                attrs={'rows': 3}
            ),
        }

    def clean_admission_number(self):

        admission_number = self.cleaned_data['admission_number']

        if User.objects.filter(username=admission_number).exists():
            raise forms.ValidationError(
                "This admission number is already registered."
            )

        return admission_number

    def clean_email(self):

        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email is already registered."
            )

        return email



from django import forms
from django.contrib.auth import get_user_model
from .models import Student

User = get_user_model()


class StudentUpdateForm(forms.ModelForm):

    # Email User model mein hai, Student model mein nahi.
    # Isliye ise separately form mein add kar rahe hain.
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter email address'
        })
    )

    class Meta:
        model = Student

        fields = [
            'first_name',
            'last_name',
            'date_of_birth',
            'gender',
            'admission_date',
            'profile_picture',
            'address',
            'status',
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'admission_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'address': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        # Existing student ka email form mein show hoga.
        if self.instance and self.instance.pk:
            self.fields['email'].initial = self.instance.user.email

    def clean_email(self):

        email = self.cleaned_data['email']

        # Check karo ki email kisi doosre account ke paas toh nahi.
        existing_user = User.objects.filter(
            email__iexact=email
        ).exclude(
            pk=self.instance.user_id
        )

        if existing_user.exists():
            raise forms.ValidationError(
                'This email is already registered.'
            )

        return email


from django import forms
from django.contrib.auth import get_user_model
from django.db import transaction
from .models import Parent, StudentParent, Student

User = get_user_model()


# class ParentRegistrationForm(forms.ModelForm):

#     first_name = forms.CharField(max_length=150)
#     last_name = forms.CharField(max_length=150)
#     email = forms.EmailField()

#     class Meta:
#         model = Parent
#         fields = [
#             'first_name',
#             'last_name',
#             'email',
#             'occupation',
#             'alternate_phone',
#         ]

#     def __init__(self, *args, **kwargs):
#         self.parent_user = kwargs.pop('parent_user', None)
#         super().__init__(*args, **kwargs)

#     def save(self, commit=True):
#         parent = super().save(commit=False)

#         if self.parent_user:
#             user = self.parent_user
#             user.first_name = self.cleaned_data['first_name']
#             user.last_name = self.cleaned_data['last_name']
#             user.email = self.cleaned_data['email']

#             if commit:
#                 with transaction.atomic():
#                     user.save()
#                     parent.user = user
#                     parent.save()

#         return parent




class ParentRegistrationForm(forms.ModelForm):

    user = forms.ModelChoiceField(
        queryset=User.objects.filter(role='PARENT'),
        empty_label="Select Parent Account"
    )

    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField()

    class Meta:
        model = Parent
        fields = [
            'user',
            'first_name',
            'last_name',
            'email',
            'occupation',
            'alternate_phone',
        ]

    def clean_user(self):
        user = self.cleaned_data['user']

        if Parent.objects.filter(user=user).exists():
            raise forms.ValidationError(
                "This user already has a parent profile."
            )

        return user

    def save(self, commit=True):
        parent = super().save(commit=False)

        user = self.cleaned_data['user']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']

        parent.user = user

        if commit:
            with transaction.atomic():
                user.save()
                parent.save()

        return parent




from django import forms
from .models import StudentParent, Student, Parent


class StudentParentForm(forms.ModelForm):

    class Meta:
        model = StudentParent

        fields = [
            'student',
            'parent',
            'relationship',
        ]

        widgets = {
            'student': forms.Select(attrs={
                'class': 'form-control'
            }),

            'parent': forms.Select(attrs={
                'class': 'form-control'
            }),

            'relationship': forms.Select(attrs={
                'class': 'form-control'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['student'].queryset = Student.objects.filter(
            status='ACTIVE'
        ).order_by('first_name')

        self.fields['parent'].queryset = Parent.objects.select_related(
            'user'
        ).order_by('user__first_name')
