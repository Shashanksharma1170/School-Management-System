
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth.decorators import user_passes_test

from .forms import StudentAdmissionForm

User = get_user_model()


def is_school_admin(user):
    return (
        user.is_authenticated and
        (user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL'])
    )


@user_passes_test(is_school_admin)
def student_admission(request):

    if request.method == 'POST':

        form = StudentAdmissionForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            student = form.save(commit=False)

            user = User(
                username=student.admission_number,
                email=form.cleaned_data['email'],
                first_name=student.first_name,
                last_name=student.last_name,
                role='STUDENT'
            )

            user.set_unusable_password()
            user.save()

            student.user = user
            student.save()

            messages.success(
                request,
                'Student admission completed successfully!'
            )

            return redirect('student_admission')

    else:

        form = StudentAdmissionForm()

    return render(
        request,
        'students/student_form.html',
        {'form': form}
    )




from django.shortcuts import render
from django.contrib.auth.decorators import user_passes_test
from django.core.paginator import Paginator
from django.db.models import Q

from .models import Student


@user_passes_test(is_school_admin)
def student_list(request):

    students = Student.objects.select_related('user').all()

    # Search functionality
    search_query = request.GET.get('search', '')

    if search_query:
        students = students.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(admission_number__icontains=search_query) |
            Q(user__email__icontains=search_query)
        )

    # Filter by student status
    status = request.GET.get('status', '')

    if status:
        students = students.filter(status=status)

    # Pagination
    paginator = Paginator(students.order_by('-created_at'), 10)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'search_query': search_query,
        'selected_status': status,
    }

    return render(
        request,
        'students/student_list.html',
        context
    )



from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
@login_required
@user_passes_test(is_school_admin)
def student_detail(request, pk):

    # Get student using primary key.
    # select_related fetches related User data efficiently.
    # prefetch_related fetches parent relationship data efficiently.
    student = get_object_or_404(
        Student.objects.select_related('user').prefetch_related(
            'parent_relationships__parent__user'
        ),
        pk=pk
    )

    # Send student data to HTML template.
    context = {
        'student': student
    }

    return render(
        request,
        'students/student_detail.html',
        context
    )




from django.db import transaction
from django.contrib.auth.decorators import login_required
from .forms import StudentUpdateForm


@login_required
@user_passes_test(is_school_admin)
def student_edit(request, pk):

    # Student ko database se find karo.
    student = get_object_or_404(
        Student.objects.select_related('user'),
        pk=pk
    )

    if request.method == 'POST':

        # Existing student data ko submitted data se update karo.
        form = StudentUpdateForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():

            # Student aur User dono updates ek transaction mein.
            with transaction.atomic():

                updated_student = form.save(commit=False)

                # Email User model mein update hoga.
                student.user.email = form.cleaned_data['email']
                student.user.save(update_fields=['email'])

                # Student model save hoga.
                updated_student.save()

            messages.success(
                request,
                'Student information updated successfully!'
            )

            return redirect(
                'student_detail',
                pk=student.pk
            )

    else:

        # GET request par existing information load hogi.
        form = StudentUpdateForm(instance=student)

    context = {
        'form': form,
        'student': student
    }

    return render(
        request,
        'students/student_edit.html',
        context
    )


from .forms import ParentRegistrationForm
from .models import Parent
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, redirect


@login_required
@user_passes_test(is_school_admin)
def parent_create(request):

    if request.method == 'POST':
        form = ParentRegistrationForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Parent profile created successfully!'
            )

            return redirect('parent_list')

    else:
        form = ParentRegistrationForm()

    return render(
        request,
        'students/parent_form.html',
        {'form': form}
    )



@login_required
@user_passes_test(is_school_admin)
def parent_list(request):

    parents = Parent.objects.select_related(
        'user'
    ).order_by('user__first_name')

    return render(
        request,
        'students/parent_list.html',
        {'parents': parents}
    )



from .forms import StudentParentForm
from .models import StudentParent


@login_required
@user_passes_test(is_school_admin)
def student_parent_create(request):

    if request.method == 'POST':
        form = StudentParentForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Parent successfully linked with student!'
            )

            return redirect('student_parent_list')

    else:
        form = StudentParentForm()

    return render(
        request,
        'students/student_parent_form.html',
        {'form': form}
    )


@login_required
@user_passes_test(is_school_admin)
def student_parent_list(request):

    relationships = StudentParent.objects.select_related(
        'student',
        'parent__user'
    ).order_by('student__first_name')

    return render(
        request,
        'students/student_parent_list.html',
        {'relationships': relationships}
    )


# from django.shortcuts import get_object_or_404
# from .models import Parent, StudentParent


# @login_required
# def parent_dashboard(request):

#     if request.user.role != 'PARENT':
#         messages.error(request, 'You are not authorized to access this page.')
#         return redirect('dashboard')

#     parent = get_object_or_404(
#         Parent,
#         user=request.user
#     )

#     relationships = StudentParent.objects.filter(
#         parent=parent
#     ).select_related(
#         'student'
#     )

#     return render(
#         request,
#         'students/parent_dashboard.html',
#         {
#             'parent': parent,
#             'relationships': relationships,
#         }
#     )


# from academics.models import Attendance

# @login_required
# def parent_dashboard(request):

#     if request.user.role != 'PARENT':
#         messages.error(request, 'You are not authorized to access this page.')
#         return redirect('dashboard')

#     parent = get_object_or_404(
#         Parent,
#         user=request.user
#     )

#     relationships = StudentParent.objects.filter(
#         parent=parent
#     ).select_related('student')

#     children_data = []

#     for relationship in relationships:

#         student = relationship.student

#         attendance_records = Attendance.objects.filter(
#             enrollment__student=student
#         )

#         total_days = attendance_records.count()

#         present_days = attendance_records.filter(
#             status='PRESENT'
#         ).count()

#         absent_days = attendance_records.filter(
#             status='ABSENT'
#         ).count()

#         late_days = attendance_records.filter(
#             status='LATE'
#         ).count()

#         half_days = attendance_records.filter(
#             status='HALF_DAY'
#         ).count()

#         attended_days = present_days + late_days + (half_days * 0.5)

#         if total_days > 0:
#             attendance_percentage = round(
#                 (attended_days / total_days) * 100, 2
#             )
#         else:
#             attendance_percentage = 0

#         children_data.append({
#             'student': student,
#             'relationship': relationship.get_relationship_display(),
#             'total_days': total_days,
#             'present_days': present_days,
#             'absent_days': absent_days,
#             'late_days': late_days,
#             'half_days': half_days,
#             'attendance_percentage': attendance_percentage,
#         })

#     return render(
#         request,
#         'students/parent_dashboard.html',
#         {
#             'parent': parent,
#             'relationships': relationships,
#             'children_data': children_data,
#         }
#     )



from fees.models import StudentFee, FeePayment
from academics.models import Attendance
from decimal import Decimal


@login_required
def parent_dashboard(request):

    # Only parents can access this dashboard
    if request.user.role != 'PARENT':
        messages.error(
            request,
            'You are not authorized to access this page.'
        )
        return redirect('dashboard')

    parent = get_object_or_404(
        Parent,
        user=request.user
    )

    relationships = StudentParent.objects.filter(
        parent=parent
    ).select_related('student')

    children_data = []

    for relationship in relationships:

        student = relationship.student

        # -----------------------------
        # ATTENDANCE DETAILS
        # -----------------------------

        attendance_records = Attendance.objects.filter(
            enrollment__student=student
        )

        total_days = attendance_records.count()

        present_days = attendance_records.filter(
            status='PRESENT'
        ).count()

        absent_days = attendance_records.filter(
            status='ABSENT'
        ).count()

        late_days = attendance_records.filter(
            status='LATE'
        ).count()

        half_days = attendance_records.filter(
            status='HALF_DAY'
        ).count()

        attended_days = (
            present_days + late_days + (half_days * 0.5)
        )

        attendance_percentage = (
            round((attended_days / total_days) * 100, 2)
            if total_days > 0 else 0
        )

        # -----------------------------
        # FEE DETAILS
        # -----------------------------

        student_fees = StudentFee.objects.filter(
            enrollment__student=student
        ).select_related(
            'fee_structure',
            'enrollment'
        )

        total_fees = sum(
            (fee.total_amount for fee in student_fees),
            Decimal('0.00')
        )

        total_paid = sum(
            (fee.paid_amount for fee in student_fees),
            Decimal('0.00')
        )

        total_balance = sum(
            (fee.balance_amount for fee in student_fees),
            Decimal('0.00')
        )

        # -----------------------------
        # PAYMENT HISTORY
        # -----------------------------

        payment_history = FeePayment.objects.filter(
            student_fee__enrollment__student=student
        ).select_related(
            'student_fee__fee_structure'
        ).order_by('-payment_date', '-created_at')

        children_data.append({
            'student': student,
            'relationship': relationship.get_relationship_display(),

            # Attendance
            'total_days': total_days,
            'present_days': present_days,
            'absent_days': absent_days,
            'late_days': late_days,
            'half_days': half_days,
            'attendance_percentage': attendance_percentage,

            # Fees
            'student_fees': student_fees,
            'total_fees': total_fees,
            'total_paid': total_paid,
            'total_balance': total_balance,

            # Payments
            'payment_history': payment_history,
        })

    return render(
        request,
        'students/parent_dashboard.html',
        {
            'parent': parent,
            'relationships': relationships,
            'children_data': children_data,
        }
    )
