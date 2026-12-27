
from django import forms
from django.contrib.auth import get_user_model
from .models import Teacher

User = get_user_model()


class TeacherForm(forms.ModelForm):

    # user = forms.ModelChoiceField(
        # queryset=User.objects.filter(role='TEACHERS'),
#         queryset=User.objects.filter(
#         role='TEACHERS'
#         ).exclude(
#     id__in=Teacher.objects.values_list('user_id', flat=True)
# ),
   
    #     empty_label="Select Teacher Account"
    # )


    user = forms.ModelChoiceField(
    queryset=User.objects.filter(role='TEACHERS'),
    empty_label="Select Teacher Account"
)

    first_name = forms.CharField(
        max_length=150,
        label="First Name"
    )

    last_name = forms.CharField(
        max_length=150,
        label="Last Name"
    )

    email = forms.EmailField(
        label="Email Address"
    )

    class Meta:
        model = Teacher
        fields = [
            'user',
            'first_name',
            'last_name',
            'email',
            'employee_id',
            'qualification',
            'designation',
            'joining_date',
            'status',
        ]

        widgets = {
            'joining_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }

    # def clean_user(self):
    #     user = self.cleaned_data['user']

    #     if Teacher.objects.filter(user=user).exists():
    #         raise forms.ValidationError(
    #             "This user already has a teacher profile."
    #         )

    #     return user



    def clean_user(self):
         user = self.cleaned_data['user']

         existing = Teacher.objects.filter(user=user)

         if self.instance.pk:
          existing = existing.exclude(pk=self.instance.pk)

         if existing.exists():
          raise forms.ValidationError(
            "This user already has a teacher profile."
        )

         return user

    def save(self, commit=True):

        teacher = super().save(commit=False)

        user = teacher.user

        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']

        if commit:
            user.save()
            teacher.save()

        return teacher
