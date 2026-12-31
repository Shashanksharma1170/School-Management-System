
# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages

# from .models import FeeStructure, StudentFee, FeePayment
# from .forms import FeeStructureForm, StudentFeeForm

# from .forms import FeeStructureForm
# from .forms import FeeStructureForm, StudentFeeForm, FeePaymentForm

# from django.db.models import Q
# from academics.models import SchoolClass

# from django.db.models import Sum
# from django.db.models.functions import TruncMonth
# from django.utils import timezone
# import json

# from django.db.models import Sum, Q


# from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
# from django.db.models import Sum
# from .models import StudentFee

# from academics.models import SchoolClass
# from students.models import Parent, StudentParent

# def is_fee_admin(user):
#     return user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL']


# @login_required
# def fee_structure_list(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view fee structures.')
#         return redirect('dashboard')

#     fee_structures = FeeStructure.objects.select_related(
#         'academic_year',
#         'school_class'
#     ).order_by('-created_at')

#     return render(
#         request,
#         'fees/fee_structure_list.html',
#         {'fee_structures': fee_structures}
#     )



# @login_required
# def create_fee_structure(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to create fee structures.')
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = FeeStructureForm(request.POST)

#         if form.is_valid():
#             form.save()

#             messages.success(
#                 request,
#                 'Fee structure created successfully!'
#             )

#             return redirect('fee_structure_list')

#     else:
#         form = FeeStructureForm()

#     return render(
#         request,
#         'fees/create_fee_structure.html',
#         {'form': form}
#     )



# @login_required
# def assign_student_fee(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to assign fees.')
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = StudentFeeForm(request.POST)

#         if form.is_valid():
#             form.save()

#             messages.success(
#                 request,
#                 'Fee successfully assigned to student!'
#             )

#             # return redirect('student_fee_list')
#             # return redirect('fee_structure_list')
#             return redirect('student_fee_list')

#     else:
#         form = StudentFeeForm()

#     return render(
#         request,
#         'fees/assign_student_fee.html',
#         {'form': form}
#     )



# @login_required
# def student_fee_list(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view student fees.')
#         return redirect('dashboard')

#     student_fees = StudentFee.objects.select_related(
#         'enrollment__student',
#         'enrollment__section',
#         'fee_structure',
#         'enrollment__academic_year'
#     ).order_by('-created_at')

#     return render(
#         request,
#         'fees/student_fee_list.html',
#         {'student_fees': student_fees}
#     )


# @login_required
# def record_fee_payment(request):
#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to record payments.')
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = FeePaymentForm(request.POST)

#         if form.is_valid():
#             payment = form.save(commit=False)
#             payment.received_by = request.user
#             payment.save()

#             messages.success(request, 'Fee payment recorded successfully!')
#             return redirect('student_fee_list')
#     else:
#         form = FeePaymentForm()

#     return render(
#         request,
#         'fees/record_fee_payment.html',
#         {'form': form}
#     )



# @login_required
# def payment_history(request):
#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view payment history.')
#         return redirect('dashboard')

#     payments = FeePayment.objects.select_related(
#         'student_fee__enrollment__student',
#         'student_fee__fee_structure',
#         'received_by'
#     ).order_by('-payment_date', '-created_at')

#     return render(
#         request,
#         'fees/payment_history.html',
#         {'payments': payments}
#     )



# @login_required
# def fee_receipt(request, payment_id):
#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view receipts.')
#         return redirect('dashboard')

#     payment = get_object_or_404(
#         FeePayment.objects.select_related(
#             'student_fee__enrollment__student',
#             'student_fee__fee_structure',
#             'received_by'
#         ),
#         id=payment_id
#     )

#     return render(
#         request,
#         'fees/fee_receipt.html',
#         {'payment': payment}
#     )



# @login_required
# def student_fee_list(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view student fees.')
#         return redirect('dashboard')

#     student_fees = StudentFee.objects.select_related(
#         'enrollment__student',
#         'enrollment__section__school_class',
#         'fee_structure',
#         'enrollment__academic_year'
#     ).order_by('-created_at')

#     # Search by student name or admission number
#     search_query = request.GET.get('search', '').strip()

#     if search_query:
#         student_fees = student_fees.filter(
#             Q(enrollment__student__first_name__icontains=search_query) |
#             Q(enrollment__student__last_name__icontains=search_query) |
#             Q(enrollment__student__admission_number__icontains=search_query)
#         )

#     # Filter by class
#     selected_class = request.GET.get('class', '')

#     if selected_class:
#         student_fees = student_fees.filter(
#             enrollment__section__school_class_id=selected_class
#         )

#     # Filter by payment status
#     selected_status = request.GET.get('status', '')

#     if selected_status:
#         student_fees = [
#             fee for fee in student_fees
#             if fee.payment_status == selected_status
#         ]

#     classes = SchoolClass.objects.all().order_by('numeric_order')

#     return render(
#         request,
#         'fees/student_fee_list.html',
#         {
#             'student_fees': student_fees,
#             'search_query': search_query,
#             'classes': classes,
#             'selected_class': selected_class,
#             'selected_status': selected_status,
#         }
#     )



# @login_required
# def fee_collection_report(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view this report.')
#         return redirect('dashboard')

#     student_fees = list(
#     StudentFee.objects.select_related(
#         'enrollment__student',
#         'enrollment__section__school_class',
#         'fee_structure'
#     )
# )

#     # student_fees = list(
#     #     StudentFee.objects.select_related(
#     #         'enrollment__student',
#     #         'fee_structure'
#     #     )
#     # )

#     # Financial summary
#     total_fees = sum(fee.total_amount for fee in student_fees)
#     total_collected = sum(fee.paid_amount for fee in student_fees)
#     total_pending = total_fees - total_collected

#     collection_rate = (
#         round((total_collected / total_fees) * 100, 1)
#         if total_fees > 0 else 0
#     )

#     paid_count = sum(1 for fee in student_fees if fee.payment_status == 'PAID')
#     partial_count = sum(1 for fee in student_fees if fee.payment_status == 'PARTIAL')
#     pending_count = sum(1 for fee in student_fees if fee.payment_status == 'PENDING')

#     # Last 6 months collection data
#     today = timezone.localdate()
#     current_month = today.replace(day=1)

#     months = []

#     for i in range(6):
#         month = current_month

#         for _ in range(i):
#             month = (month - timezone.timedelta(days=1)).replace(day=1)

#         months.append(month)

#     months.reverse()

#     monthly_data = FeePayment.objects.filter(
#         payment_date__gte=months[0],
#         payment_date__lte=today
#     ).annotate(
#         month=TruncMonth('payment_date')
#     ).values('month').annotate(
#         total=Sum('amount')
#     )

#     monthly_dict = {
#         item['month'].strftime('%Y-%m'): float(item['total'])
#         for item in monthly_data
#     }

#     monthly_labels = [month.strftime('%b %Y') for month in months]

#     monthly_collections = [
#         monthly_dict.get(month.strftime('%Y-%m'), 0)
#         for month in months
#     ]

#     # NEW CODE
#         # Class-wise revenue analysis
#     class_revenue = {}

#     for fee in student_fees:
#         class_name = fee.enrollment.section.school_class.name

#         if class_name not in class_revenue:
#             class_revenue[class_name] = {
#                 'collected': 0,
#                 'pending': 0,
#             }

#         class_revenue[class_name]['collected'] += float(fee.paid_amount)
#         class_revenue[class_name]['pending'] += float(fee.balance_amount)

#     class_labels = list(class_revenue.keys())

#     class_collected = [
#         class_revenue[name]['collected']
#         for name in class_labels
#     ]

#     class_pending = [
#         class_revenue[name]['pending']
#         for name in class_labels
#     ]


#     # NEW CODE
#         # Payment method analysis
#     payment_methods = FeePayment.objects.values(
#         'payment_method'
#     ).annotate(
#         total=Sum('amount')
#     ).order_by('payment_method')

#     method_labels = [
#         item['payment_method']
#         for item in payment_methods
#     ]

#     method_amounts = [
#         float(item['total'])
#         for item in payment_methods
#     ]


#         # Recent transactions
#     recent_transactions = FeePayment.objects.select_related(
#         'student_fee__enrollment__student',
#         'student_fee__fee_structure',
#         'received_by'
#     ).order_by('-payment_date', '-created_at')[:10]


#         # Top 10 fee defaulters
#     top_defaulters = sorted(
#         [
#             fee for fee in student_fees
#             if fee.balance_amount > 0
#         ],
#         key=lambda fee: fee.balance_amount,
#         reverse=True
#     )[:10]

#     context = {
#         'total_fees': total_fees,
#         'total_collected': total_collected,
#         'total_pending': total_pending,
#         'collection_rate': collection_rate,
#         'paid_count': paid_count,
#         'partial_count': partial_count,
#         'pending_count': pending_count,

#         'monthly_labels': json.dumps(monthly_labels),
#         'monthly_collections': json.dumps(monthly_collections),

#         'class_labels': json.dumps(class_labels),
#         'class_collected': json.dumps(class_collected),
#         'class_pending': json.dumps(class_pending),
#         'method_labels': json.dumps(method_labels),
#         'method_amounts': json.dumps(method_amounts),
#         'recent_transactions': recent_transactions,
#         'top_defaulters': top_defaulters,
#     }

#     return render(request, 'fees/fee_collection_report.html', context)



# # from django.db.models import Sum, Count
# # from .models import StudentFee


# # @login_required
# # def fee_collection_report(request):

# #     if not is_fee_admin(request.user):
# #         messages.error(request, "You are not authorized to view this report.")
# #         return redirect('dashboard')

# #     student_fees = StudentFee.objects.select_related(
# #         'enrollment__student',
# #         'fee_structure'
# #     )

# #     total_fees = student_fees.aggregate(
# #         total=Sum('total_amount')
# #     )['total'] or 0

# #     total_collected = student_fees.aggregate(
# #         total=Sum('paid_amount')
# #     )['total'] or 0

# #     total_pending = total_fees - total_collected

# #     paid_count = student_fees.filter(
# #         payment_status='PAID'
# #     ).count()

# #     partial_count = student_fees.filter(
# #         payment_status='PARTIAL'
# #     ).count()

# #     pending_count = student_fees.filter(
# #         payment_status='PENDING'
# #     ).count()

# #     context = {
# #         'total_fees': total_fees,
# #         'total_collected': total_collected,
# #         'total_pending': total_pending,
# #         'paid_count': paid_count,
# #         'partial_count': partial_count,
# #         'pending_count': pending_count,
# #     }

# #     return render(
# #         request,
# #         'fees/fee_collection_report.html',
# #         context
# #     )




# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
# from django.db.models import Q, Sum
# from django.db.models.functions import TruncMonth
# from django.utils import timezone
# import json

# from .models import FeeStructure, StudentFee, FeePayment
# from .forms import FeeStructureForm, StudentFeeForm, FeePaymentForm
# from academics.models import SchoolClass
# from students.models import Parent, StudentParent


# def is_fee_admin(user):
#     return user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL']


# @login_required
# def fee_structure_list(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view fee structures.')
#         return redirect('dashboard')

#     fee_structures = FeeStructure.objects.select_related(
#         'academic_year',
#         'school_class'
#     ).order_by('-created_at')

#     return render(
#         request,
#         'fees/fee_structure_list.html',
#         {'fee_structures': fee_structures}
#     )


# @login_required
# def create_fee_structure(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to create fee structures.')
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = FeeStructureForm(request.POST)

#         if form.is_valid():
#             form.save()

#             messages.success(
#                 request,
#                 'Fee structure created successfully!'
#             )

#             return redirect('fee_structure_list')

#     else:
#         form = FeeStructureForm()

#     return render(
#         request,
#         'fees/create_fee_structure.html',
#         {'form': form}
#     )


# @login_required
# def assign_student_fee(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to assign fees.')
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = StudentFeeForm(request.POST)

#         if form.is_valid():
#             form.save()

#             messages.success(
#                 request,
#                 'Fee successfully assigned to student!'
#             )

#             return redirect('student_fee_list')

#     else:
#         form = StudentFeeForm()

#     return render(
#         request,
#         'fees/assign_student_fee.html',
#         {'form': form}
#     )


# @login_required
# def student_fee_list(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view student fees.')
#         return redirect('dashboard')

#     student_fees = StudentFee.objects.select_related(
#         'enrollment__student',
#         'enrollment__section__school_class',
#         'fee_structure',
#         'enrollment__academic_year'
#     ).order_by('-created_at')

#     # Search by student name or admission number
#     search_query = request.GET.get('search', '').strip()

#     if search_query:
#         student_fees = student_fees.filter(
#             Q(enrollment__student__first_name__icontains=search_query) |
#             Q(enrollment__student__last_name__icontains=search_query) |
#             Q(enrollment__student__admission_number__icontains=search_query)
#         )

#     # Filter by class
#     selected_class = request.GET.get('class', '')

#     if selected_class:
#         student_fees = student_fees.filter(
#             enrollment__section__school_class_id=selected_class
#         )

#     # Filter by payment status
#     selected_status = request.GET.get('status', '')

#     if selected_status:
#         student_fees = [
#             fee for fee in student_fees
#             if fee.payment_status == selected_status
#         ]

#     classes = SchoolClass.objects.all().order_by('numeric_order')

#     return render(
#         request,
#         'fees/student_fee_list.html',
#         {
#             'student_fees': student_fees,
#             'search_query': search_query,
#             'classes': classes,
#             'selected_class': selected_class,
#             'selected_status': selected_status,
#         }
#     )


# @login_required
# def record_fee_payment(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to record payments.')
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = FeePaymentForm(request.POST)

#         if form.is_valid():
#             payment = form.save(commit=False)
#             payment.received_by = request.user
#             payment.save()

#             messages.success(request, 'Fee payment recorded successfully!')
#             return redirect('student_fee_list')

#     else:
#         form = FeePaymentForm()

#     return render(
#         request,
#         'fees/record_fee_payment.html',
#         {'form': form}
#     )


# @login_required
# def payment_history(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view payment history.')
#         return redirect('dashboard')

#     payments = FeePayment.objects.select_related(
#         'student_fee__enrollment__student',
#         'student_fee__fee_structure',
#         'received_by'
#     ).order_by('-payment_date', '-created_at')

#     return render(
#         request,
#         'fees/payment_history.html',
#         {'payments': payments}
#     )


# @login_required
# def fee_receipt(request, payment_id):

#     payment = get_object_or_404(
#         FeePayment.objects.select_related(
#             'student_fee__enrollment__student',
#             'student_fee__fee_structure',
#             'received_by'
#         ),
#         id=payment_id
#     )

#     # Admin and Principal can access all receipts
#     if is_fee_admin(request.user):
#         pass

#     # Parent can access only their linked child's receipt
#     elif request.user.role == 'PARENT':

#         parent = Parent.objects.filter(
#             user=request.user
#         ).first()

#         if not parent:
#             messages.error(request, 'Parent profile not found.')
#             return redirect('dashboard')

#         student = payment.student_fee.enrollment.student

#         is_linked = StudentParent.objects.filter(
#             parent=parent,
#             student=student
#         ).exists()

#         if not is_linked:
#             messages.error(
#                 request,
#                 'You are not authorized to view this receipt.'
#             )
#             return redirect('dashboard')

#     else:
#         messages.error(
#             request,
#             'You are not authorized to view receipts.'
#         )
#         return redirect('dashboard')

#     return render(
#         request,
#         'fees/fee_receipt.html',
#         {'payment': payment}
#     )


# @login_required
# def fee_collection_report(request):

#     if not is_fee_admin(request.user):
#         messages.error(request, 'You are not authorized to view this report.')
#         return redirect('dashboard')

#     student_fees = list(
#         StudentFee.objects.select_related(
#             'enrollment__student',
#             'enrollment__section__school_class',
#             'fee_structure'
#         )
#     )

#     # Financial summary
#     total_fees = sum(fee.total_amount for fee in student_fees)
#     total_collected = sum(fee.paid_amount for fee in student_fees)
#     total_pending = total_fees - total_collected

#     collection_rate = (
#         round((total_collected / total_fees) * 100, 1)
#         if total_fees > 0 else 0
#     )

#     paid_count = sum(
#         1 for fee in student_fees
#         if fee.payment_status == 'PAID'
#     )

#     partial_count = sum(
#         1 for fee in student_fees
#         if fee.payment_status == 'PARTIAL'
#     )

#     pending_count = sum(
#         1 for fee in student_fees
#         if fee.payment_status == 'PENDING'
#     )

#     # Last 6 months collection data
#     today = timezone.localdate()
#     current_month = today.replace(day=1)

#     months = []

#     for i in range(6):
#         month = current_month

#         for _ in range(i):
#             month = (month - timezone.timedelta(days=1)).replace(day=1)

#         months.append(month)

#     months.reverse()

#     monthly_data = FeePayment.objects.filter(
#         payment_date__gte=months[0],
#         payment_date__lte=today
#     ).annotate(
#         month=TruncMonth('payment_date')
#     ).values('month').annotate(
#         total=Sum('amount')
#     )

#     monthly_dict = {
#         item['month'].strftime('%Y-%m'): float(item['total'])
#         for item in monthly_data
#     }

#     monthly_labels = [
#         month.strftime('%b %Y')
#         for month in months
#     ]

#     monthly_collections = [
#         monthly_dict.get(month.strftime('%Y-%m'), 0)
#         for month in months
#     ]

#     # Class-wise revenue analysis
#     class_revenue = {}

#     for fee in student_fees:

#         class_name = fee.enrollment.section.school_class.name

#         if class_name not in class_revenue:
#             class_revenue[class_name] = {
#                 'collected': 0,
#                 'pending': 0,
#             }

#         class_revenue[class_name]['collected'] += float(fee.paid_amount)
#         class_revenue[class_name]['pending'] += float(fee.balance_amount)

#     class_labels = list(class_revenue.keys())

#     class_collected = [
#         class_revenue[name]['collected']
#         for name in class_labels
#     ]

#     class_pending = [
#         class_revenue[name]['pending']
#         for name in class_labels
#     ]

#     # Payment method analysis
#     payment_methods = FeePayment.objects.values(
#         'payment_method'
#     ).annotate(
#         total=Sum('amount')
#     ).order_by('payment_method')

#     method_labels = [
#         item['payment_method']
#         for item in payment_methods
#     ]

#     method_amounts = [
#         float(item['total'])
#         for item in payment_methods
#     ]

#     # Recent transactions
#     recent_transactions = FeePayment.objects.select_related(
#         'student_fee__enrollment__student',
#         'student_fee__fee_structure',
#         'received_by'
#     ).order_by('-payment_date', '-created_at')[:10]

#     # Top 10 fee defaulters
#     top_defaulters = sorted(
#         [
#             fee for fee in student_fees
#             if fee.balance_amount > 0
#         ],
#         key=lambda fee: fee.balance_amount,
#         reverse=True
#     )[:10]

#     context = {
#         'total_fees': total_fees,
#         'total_collected': total_collected,
#         'total_pending': total_pending,
#         'collection_rate': collection_rate,
#         'paid_count': paid_count,
#         'partial_count': partial_count,
#         'pending_count': pending_count,

#         'monthly_labels': json.dumps(monthly_labels),
#         'monthly_collections': json.dumps(monthly_collections),

#         'class_labels': json.dumps(class_labels),
#         'class_collected': json.dumps(class_collected),
#         'class_pending': json.dumps(class_pending),

#         'method_labels': json.dumps(method_labels),
#         'method_amounts': json.dumps(method_amounts),

#         'recent_transactions': recent_transactions,
#         'top_defaulters': top_defaulters,
#     }

#     return render(
#         request,
#         'fees/fee_collection_report.html',
#         context
#     )







# from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.decorators import login_required
# from django.contrib import messages
# from django.db.models import Q, Sum
# from django.db.models.functions import TruncMonth
# from django.utils import timezone
# from datetime import timedelta
# from decimal import Decimal
# import json

# from .models import FeeStructure, StudentFee, FeePayment
# from .forms import FeeStructureForm, StudentFeeForm, FeePaymentForm
# from academics.models import SchoolClass
# from students.models import Parent, StudentParent


# def is_fee_admin(user):
#     return user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL']


# @login_required
# def fee_structure_list(request):

#     if not is_fee_admin(request.user):
#         messages.error(
#             request,
#             'You are not authorized to view fee structures.'
#         )
#         return redirect('dashboard')

#     fee_structures = FeeStructure.objects.select_related(
#         'academic_year',
#         'school_class'
#     ).order_by('-created_at')

#     return render(
#         request,
#         'fees/fee_structure_list.html',
#         {'fee_structures': fee_structures}
#     )


# @login_required
# def create_fee_structure(request):

#     if not is_fee_admin(request.user):
#         messages.error(
#             request,
#             'You are not authorized to create fee structures.'
#         )
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = FeeStructureForm(request.POST)

#         if form.is_valid():
#             form.save()

#             messages.success(
#                 request,
#                 'Fee structure created successfully!'
#             )

#             return redirect('fee_structure_list')

#     else:
#         form = FeeStructureForm()

#     return render(
#         request,
#         'fees/create_fee_structure.html',
#         {'form': form}
#     )


# @login_required
# def assign_student_fee(request):

#     if not is_fee_admin(request.user):
#         messages.error(
#             request,
#             'You are not authorized to assign fees.'
#         )
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = StudentFeeForm(request.POST)

#         if form.is_valid():
#             form.save()

#             messages.success(
#                 request,
#                 'Fee successfully assigned to student!'
#             )

#             return redirect('student_fee_list')

#     else:
#         form = StudentFeeForm()

#     return render(
#         request,
#         'fees/assign_student_fee.html',
#         {'form': form}
#     )


# @login_required
# def student_fee_list(request):

#     if not is_fee_admin(request.user):
#         messages.error(
#             request,
#             'You are not authorized to view student fees.'
#         )
#         return redirect('dashboard')

#     student_fees = StudentFee.objects.select_related(
#         'enrollment__student',
#         'enrollment__section__school_class',
#         'fee_structure',
#         'enrollment__academic_year'
#     ).order_by('-created_at')

#     # Search by student name or admission number
#     search_query = request.GET.get('search', '').strip()

#     if search_query:
#         student_fees = student_fees.filter(
#             Q(enrollment__student__first_name__icontains=search_query) |
#             Q(enrollment__student__last_name__icontains=search_query) |
#             Q(enrollment__student__admission_number__icontains=search_query)
#         )

#     # Filter by class
#     selected_class = request.GET.get('class', '').strip()

#     if selected_class:
#         if selected_class.isdigit():
#             student_fees = student_fees.filter(
#                 enrollment__section__school_class_id=selected_class
#             )
#         else:
#             selected_class = ''

#     # Filter by payment status
#     selected_status = request.GET.get('status', '').strip().upper()

#     valid_statuses = ['PAID', 'PARTIAL', 'PENDING']

#     if selected_status not in valid_statuses:
#         selected_status = ''

#     if selected_status:
#         student_fees = [
#             fee for fee in student_fees
#             if fee.payment_status == selected_status
#         ]

#     classes = SchoolClass.objects.all().order_by('numeric_order')

#     return render(
#         request,
#         'fees/student_fee_list.html',
#         {
#             'student_fees': student_fees,
#             'search_query': search_query,
#             'classes': classes,
#             'selected_class': selected_class,
#             'selected_status': selected_status,
#         }
#     )


# @login_required
# def record_fee_payment(request):

#     if not is_fee_admin(request.user):
#         messages.error(
#             request,
#             'You are not authorized to record payments.'
#         )
#         return redirect('dashboard')

#     if request.method == 'POST':
#         form = FeePaymentForm(request.POST)

#         if form.is_valid():
#             payment = form.save(commit=False)
#             payment.received_by = request.user
#             payment.save()

#             messages.success(
#                 request,
#                 'Fee payment recorded successfully!'
#             )

#             return redirect('student_fee_list')

#     else:
#         form = FeePaymentForm()

#     return render(
#         request,
#         'fees/record_fee_payment.html',
#         {'form': form}
#     )


# @login_required
# def payment_history(request):

#     if not is_fee_admin(request.user):
#         messages.error(
#             request,
#             'You are not authorized to view payment history.'
#         )
#         return redirect('dashboard')

#     payments = FeePayment.objects.select_related(
#         'student_fee__enrollment__student',
#         'student_fee__fee_structure',
#         'received_by'
#     ).order_by('-payment_date', '-created_at')

#     return render(
#         request,
#         'fees/payment_history.html',
#         {'payments': payments}
#     )


# @login_required
# def fee_receipt(request, payment_id):

#     payment = get_object_or_404(
#         FeePayment.objects.select_related(
#             'student_fee__enrollment__student',
#             'student_fee__fee_structure',
#             'received_by'
#         ),
#         id=payment_id
#     )

#     # Admin and Principal can access all receipts
#     if is_fee_admin(request.user):
#         pass

#     # Parent can access only their linked child's receipt
#     elif request.user.role == 'PARENT':

#         parent = Parent.objects.filter(
#             user=request.user
#         ).first()

#         if not parent:
#             messages.error(
#                 request,
#                 'Parent profile not found.'
#             )
#             return redirect('dashboard')

#         student = payment.student_fee.enrollment.student

#         is_linked = StudentParent.objects.filter(
#             parent=parent,
#             student=student
#         ).exists()

#         if not is_linked:
#             messages.error(
#                 request,
#                 'You are not authorized to view this receipt.'
#             )
#             return redirect('dashboard')

#     else:
#         messages.error(
#             request,
#             'You are not authorized to view receipts.'
#         )
#         return redirect('dashboard')

#     return render(
#         request,
#         'fees/fee_receipt.html',
#         {'payment': payment}
#     )


# @login_required
# def fee_collection_report(request):

#     if not is_fee_admin(request.user):
#         messages.error(
#             request,
#             'You are not authorized to view this report.'
#         )
#         return redirect('dashboard')

#     student_fees = list(
#         StudentFee.objects.select_related(
#             'enrollment__student',
#             'enrollment__section__school_class',
#             'fee_structure'
#         )
#     )

#     # Financial summary
#     total_fees = sum(
#         (fee.total_amount for fee in student_fees),
#         Decimal('0.00')
#     )

#     total_collected = sum(
#         (fee.paid_amount for fee in student_fees),
#         Decimal('0.00')
#     )

#     total_pending = total_fees - total_collected

#     collection_rate = (
#         round((total_collected / total_fees) * 100, 1)
#         if total_fees > 0 else 0
#     )

#     paid_count = sum(
#         1 for fee in student_fees
#         if fee.payment_status == 'PAID'
#     )

#     partial_count = sum(
#         1 for fee in student_fees
#         if fee.payment_status == 'PARTIAL'
#     )

#     pending_count = sum(
#         1 for fee in student_fees
#         if fee.payment_status == 'PENDING'
#     )

#     # Last 6 months collection data
#     today = timezone.localdate()
#     current_month = today.replace(day=1)

#     months = []

#     for i in range(6):
#         month = current_month

#         for _ in range(i):
#             month = (month - timedelta(days=1)).replace(day=1)

#         months.append(month)

#     months.reverse()

#     monthly_data = FeePayment.objects.filter(
#         payment_date__gte=months[0],
#         payment_date__lte=today
#     ).annotate(
#         month=TruncMonth('payment_date')
#     ).values('month').annotate(
#         total=Sum('amount')
#     )

#     monthly_dict = {
#         item['month'].strftime('%Y-%m'): float(item['total'])
#         for item in monthly_data
#     }

#     monthly_labels = [
#         month.strftime('%b %Y')
#         for month in months
#     ]

#     monthly_collections = [
#         monthly_dict.get(month.strftime('%Y-%m'), 0)
#         for month in months
#     ]

#     # Class-wise revenue analysis
#     class_revenue = {}

#     for fee in student_fees:

#         class_name = fee.enrollment.section.school_class.name

#         if class_name not in class_revenue:
#             class_revenue[class_name] = {
#                 'collected': 0,
#                 'pending': 0,
#             }

#         class_revenue[class_name]['collected'] += float(
#             fee.paid_amount
#         )

#         class_revenue[class_name]['pending'] += float(
#             fee.balance_amount
#         )

#     class_labels = list(class_revenue.keys())

#     class_collected = [
#         class_revenue[name]['collected']
#         for name in class_labels
#     ]

#     class_pending = [
#         class_revenue[name]['pending']
#         for name in class_labels
#     ]

#     # Payment method analysis
#     payment_methods = FeePayment.objects.values(
#         'payment_method'
#     ).annotate(
#         total=Sum('amount')
#     ).order_by('payment_method')

#     method_labels = [
#         item['payment_method']
#         for item in payment_methods
#     ]

#     method_amounts = [
#         float(item['total'])
#         for item in payment_methods
#     ]

#     # Recent transactions
#     recent_transactions = FeePayment.objects.select_related(
#         'student_fee__enrollment__student',
#         'student_fee__fee_structure',
#         'received_by'
#     ).order_by('-payment_date', '-created_at')[:10]

#     # Top 10 fee defaulters
#     top_defaulters = sorted(
#         [
#             fee for fee in student_fees
#             if fee.balance_amount > 0
#         ],
#         key=lambda fee: fee.balance_amount,
#         reverse=True
#     )[:10]

#     context = {
#         'total_fees': total_fees,
#         'total_collected': total_collected,
#         'total_pending': total_pending,
#         'collection_rate': collection_rate,

#         'paid_count': paid_count,
#         'partial_count': partial_count,
#         'pending_count': pending_count,

#         'monthly_labels': json.dumps(monthly_labels),
#         'monthly_collections': json.dumps(monthly_collections),

#         'class_labels': json.dumps(class_labels),
#         'class_collected': json.dumps(class_collected),
#         'class_pending': json.dumps(class_pending),

#         'method_labels': json.dumps(method_labels),
#         'method_amounts': json.dumps(method_amounts),

#         'recent_transactions': recent_transactions,
#         'top_defaulters': top_defaulters,
#     }

#     return render(
#         request,
#         'fees/fee_collection_report.html',
#         context
#     )












from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import (
    Q,
    Sum,
    F,
    Value,
    Case,
    When,
    DecimalField,
    CharField,
    ExpressionWrapper,
)
from django.db.models.functions import TruncMonth, Coalesce
from django.utils import timezone
from django.utils.dateparse import parse_date
from datetime import timedelta
from decimal import Decimal
import json

from .models import FeeStructure, StudentFee, FeePayment
from .forms import FeeStructureForm, StudentFeeForm, FeePaymentForm
from academics.models import SchoolClass
from students.models import Parent, StudentParent


def is_fee_admin(user):
    return user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL']


@login_required
def fee_structure_list(request):

    if not is_fee_admin(request.user):
        messages.error(
            request,
            'You are not authorized to view fee structures.'
        )
        return redirect('dashboard')

    fee_structures = FeeStructure.objects.select_related(
        'academic_year',
        'school_class'
    ).order_by('-created_at')

    return render(
        request,
        'fees/fee_structure_list.html',
        {'fee_structures': fee_structures}
    )


@login_required
def create_fee_structure(request):

    if not is_fee_admin(request.user):
        messages.error(
            request,
            'You are not authorized to create fee structures.'
        )
        return redirect('dashboard')

    if request.method == 'POST':
        form = FeeStructureForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Fee structure created successfully!'
            )

            return redirect('fee_structure_list')

    else:
        form = FeeStructureForm()

    return render(
        request,
        'fees/create_fee_structure.html',
        {'form': form}
    )


@login_required
def assign_student_fee(request):

    if not is_fee_admin(request.user):
        messages.error(
            request,
            'You are not authorized to assign fees.'
        )
        return redirect('dashboard')

    if request.method == 'POST':
        form = StudentFeeForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Fee successfully assigned to student!'
            )

            return redirect('student_fee_list')

    else:
        form = StudentFeeForm()

    return render(
        request,
        'fees/assign_student_fee.html',
        {'form': form}
    )


@login_required
def student_fee_list(request):

    if not is_fee_admin(request.user):
        messages.error(
            request,
            'You are not authorized to view student fees.'
        )
        return redirect('dashboard')

    decimal_field = DecimalField(
        max_digits=12,
        decimal_places=2
    )

    # Optimized student fee queryset
    student_fees = StudentFee.objects.select_related(
        'enrollment__student',
        'enrollment__section__school_class',
        'fee_structure',
        'enrollment__academic_year'
    ).annotate(
        paid_total=Coalesce(
            Sum('payments__amount'),
            Value(Decimal('0.00')),
            output_field=decimal_field
        )
    ).annotate(
        total_fee_amount=ExpressionWrapper(
            F('fee_structure__amount') - F('discount_amount'),
            output_field=decimal_field
        )
    ).annotate(
        balance_total=ExpressionWrapper(
            F('total_fee_amount') - F('paid_total'),
            output_field=decimal_field
        )
    ).annotate(
        status_value=Case(
            When(
                balance_total__lte=0,
                then=Value('PAID')
            ),
            When(
                paid_total__gt=0,
                then=Value('PARTIAL')
            ),
            default=Value('PENDING'),
            output_field=CharField()
        )
    ).order_by('-created_at')

    # Search by student name or admission number
    search_query = request.GET.get(
        'search', ''
    ).strip()

    if search_query:
        student_fees = student_fees.filter(
            Q(enrollment__student__first_name__icontains=search_query) |
            Q(enrollment__student__last_name__icontains=search_query) |
            Q(enrollment__student__admission_number__icontains=search_query)
        )

    # Class filter
    selected_class = request.GET.get(
        'class', ''
    ).strip()

    if selected_class:

        if selected_class.isdigit():
            student_fees = student_fees.filter(
                enrollment__section__school_class_id=selected_class
            )
        else:
            selected_class = ''

    # Payment status filter
    selected_status = request.GET.get(
        'status', ''
    ).strip().upper()

    valid_statuses = [
        'PAID',
        'PARTIAL',
        'PENDING'
    ]

    if selected_status not in valid_statuses:
        selected_status = ''

    if selected_status:
        student_fees = student_fees.filter(
            status_value=selected_status
        )

    # Due date range filter
    due_from_input = request.GET.get(
        'due_from', ''
    ).strip()

    due_to_input = request.GET.get(
        'due_to', ''
    ).strip()

    due_from = parse_date(due_from_input)
    due_to = parse_date(due_to_input)

    if due_from:
        student_fees = student_fees.filter(
            due_date__gte=due_from
        )
    else:
        due_from_input = ''

    if due_to:
        student_fees = student_fees.filter(
            due_date__lte=due_to
        )
    else:
        due_to_input = ''

    if due_from and due_to and due_from > due_to:
        messages.error(
            request,
            'Due From date cannot be later than Due To date.'
        )

        student_fees = student_fees.none()

    classes = SchoolClass.objects.all().order_by(
        'numeric_order'
    )

    context = {
        'student_fees': student_fees,
        'search_query': search_query,
        'classes': classes,
        'selected_class': selected_class,
        'selected_status': selected_status,
        'due_from': due_from_input,
        'due_to': due_to_input,
    }

    return render(
        request,
        'fees/student_fee_list.html',
        context
    )


@login_required
def record_fee_payment(request):

    if not is_fee_admin(request.user):
        messages.error(
            request,
            'You are not authorized to record payments.'
        )
        return redirect('dashboard')

    if request.method == 'POST':
        form = FeePaymentForm(request.POST)

        if form.is_valid():
            payment = form.save(commit=False)
            payment.received_by = request.user
            payment.save()

            messages.success(
                request,
                'Fee payment recorded successfully!'
            )

            return redirect('student_fee_list')

    else:
        form = FeePaymentForm()

    return render(
        request,
        'fees/record_fee_payment.html',
        {'form': form}
    )


# @login_required
# def payment_history(request):

#     if not is_fee_admin(request.user):
#         messages.error(
#             request,
#             'You are not authorized to view payment history.'
#         )
#         return redirect('dashboard')

#     payments = FeePayment.objects.select_related(
#         'student_fee__enrollment__student',
#         'student_fee__fee_structure',
#         'received_by'
#     ).order_by(
#         '-payment_date',
#         '-created_at'
#     )

#     return render(
#         request,
#         'fees/payment_history.html',
#         {'payments': payments}
#     )


@login_required
def payment_history(request):

    if not is_fee_admin(request.user):
        messages.error(
            request,
            'You are not authorized to view payment history.'
        )
        return redirect('dashboard')

    payments = FeePayment.objects.select_related(
        'student_fee__enrollment__student',
        'student_fee__enrollment__section__school_class',
        'student_fee__fee_structure',
        'received_by'
    ).order_by(
        '-payment_date',
        '-created_at'
    )

    # Search by student name or admission number
    search_query = request.GET.get('search', '').strip()

    if search_query:
        payments = payments.filter(
            Q(student_fee__enrollment__student__first_name__icontains=search_query) |
            Q(student_fee__enrollment__student__last_name__icontains=search_query) |
            Q(student_fee__enrollment__student__admission_number__icontains=search_query)
        )

    # Class filter
    selected_class = request.GET.get('class', '').strip()

    if selected_class:
        if selected_class.isdigit():
            payments = payments.filter(
                student_fee__enrollment__section__school_class_id=selected_class
            )
        else:
            selected_class = ''

    # Payment method filter
    selected_method = request.GET.get('method', '').strip().upper()

    valid_methods = [
        choice[0] for choice in FeePayment.PAYMENT_METHOD_CHOICES
    ]

    if selected_method not in valid_methods:
        selected_method = ''

    if selected_method:
        payments = payments.filter(
            payment_method=selected_method
        )

    # Payment date range
    date_from_input = request.GET.get('date_from', '').strip()
    date_to_input = request.GET.get('date_to', '').strip()

    date_from = parse_date(date_from_input)
    date_to = parse_date(date_to_input)

    if date_from:
        payments = payments.filter(
            payment_date__gte=date_from
        )
    else:
        date_from_input = ''

    if date_to:
        payments = payments.filter(
            payment_date__lte=date_to
        )
    else:
        date_to_input = ''

    if date_from and date_to and date_from > date_to:
        messages.error(
            request,
            'From Date cannot be later than To Date.'
        )
        payments = payments.none()

    # Summary based on currently filtered records
    summary = payments.aggregate(
        total_collected=Sum('amount')
    )

    total_collected = summary['total_collected'] or Decimal('0.00')
    total_transactions = payments.count()

    classes = SchoolClass.objects.all().order_by(
        'numeric_order'
    )

    context = {
        'payments': payments,
        'search_query': search_query,
        'classes': classes,
        'selected_class': selected_class,
        'selected_method': selected_method,
        'date_from': date_from_input,
        'date_to': date_to_input,
        'payment_methods': FeePayment.PAYMENT_METHOD_CHOICES,
        'total_collected': total_collected,
        'total_transactions': total_transactions,
    }

    return render(
        request,
        'fees/payment_history.html',
        context
    )


@login_required
def fee_receipt(request, payment_id):

    payment = get_object_or_404(
        FeePayment.objects.select_related(
            'student_fee__enrollment__student',
            'student_fee__fee_structure',
            'received_by'
        ),
        id=payment_id
    )

    # Admin and Principal can access all receipts
    if is_fee_admin(request.user):
        pass

    # Parent can access only their linked child's receipt
    elif request.user.role == 'PARENT':

        parent = Parent.objects.filter(
            user=request.user
        ).first()

        if not parent:
            messages.error(
                request,
                'Parent profile not found.'
            )
            return redirect('dashboard')

        student = payment.student_fee.enrollment.student

        is_linked = StudentParent.objects.filter(
            parent=parent,
            student=student
        ).exists()

        if not is_linked:
            messages.error(
                request,
                'You are not authorized to view this receipt.'
            )
            return redirect('dashboard')

    else:
        messages.error(
            request,
            'You are not authorized to view receipts.'
        )
        return redirect('dashboard')

    return render(
        request,
        'fees/fee_receipt.html',
        {'payment': payment}
    )


# @login_required
# def fee_collection_report(request):

#     if not is_fee_admin(request.user):
#         messages.error(
#             request,
#             'You are not authorized to view this report.'
#         )
#         return redirect('dashboard')

#     student_fees = list(
#         StudentFee.objects.select_related(
#             'enrollment__student',
#             'enrollment__section__school_class',
#             'fee_structure'
#         )
#     )

#     # Financial summary
#     total_fees = sum(
#         (fee.total_amount for fee in student_fees),
#         Decimal('0.00')
#     )

#     total_collected = sum(
#         (fee.paid_amount for fee in student_fees),
#         Decimal('0.00')
#     )

#     total_pending = total_fees - total_collected

#     collection_rate = (
#         round((total_collected / total_fees) * 100, 1)
#         if total_fees > 0 else 0
#     )

#     paid_count = sum(
#         1 for fee in student_fees
#         if fee.payment_status == 'PAID'
#     )

#     partial_count = sum(
#         1 for fee in student_fees
#         if fee.payment_status == 'PARTIAL'
#     )

#     pending_count = sum(
#         1 for fee in student_fees
#         if fee.payment_status == 'PENDING'
#     )

#     # Last 6 months collection data
#     today = timezone.localdate()
#     current_month = today.replace(day=1)

#     months = []

#     for i in range(6):
#         month = current_month

#         for _ in range(i):
#             month = (
#                 month - timedelta(days=1)
#             ).replace(day=1)

#         months.append(month)

#     months.reverse()

#     monthly_data = FeePayment.objects.filter(
#         payment_date__gte=months[0],
#         payment_date__lte=today
#     ).annotate(
#         month=TruncMonth('payment_date')
#     ).values(
#         'month'
#     ).annotate(
#         total=Sum('amount')
#     )

#     monthly_dict = {
#         item['month'].strftime('%Y-%m'): float(item['total'])
#         for item in monthly_data
#     }

#     monthly_labels = [
#         month.strftime('%b %Y')
#         for month in months
#     ]

#     monthly_collections = [
#         monthly_dict.get(
#             month.strftime('%Y-%m'), 0
#         )
#         for month in months
#     ]

#     # Class-wise revenue analysis
#     class_revenue = {}

#     for fee in student_fees:

#         class_name = fee.enrollment.section.school_class.name

#         if class_name not in class_revenue:
#             class_revenue[class_name] = {
#                 'collected': 0,
#                 'pending': 0,
#             }

#         class_revenue[class_name]['collected'] += float(
#             fee.paid_amount
#         )

#         class_revenue[class_name]['pending'] += float(
#             fee.balance_amount
#         )

#     class_labels = list(class_revenue.keys())

#     class_collected = [
#         class_revenue[name]['collected']
#         for name in class_labels
#     ]

#     class_pending = [
#         class_revenue[name]['pending']
#         for name in class_labels
#     ]

#     # Payment method analysis
#     payment_methods = FeePayment.objects.values(
#         'payment_method'
#     ).annotate(
#         total=Sum('amount')
#     ).order_by('payment_method')

#     method_labels = [
#         item['payment_method']
#         for item in payment_methods
#     ]

#     method_amounts = [
#         float(item['total'])
#         for item in payment_methods
#     ]

#     # Recent transactions
#     recent_transactions = FeePayment.objects.select_related(
#         'student_fee__enrollment__student',
#         'student_fee__fee_structure',
#         'received_by'
#     ).order_by(
#         '-payment_date',
#         '-created_at'
#     )[:10]

#     # Top 10 fee defaulters
#     top_defaulters = sorted(
#         [
#             fee for fee in student_fees
#             if fee.balance_amount > 0
#         ],
#         key=lambda fee: fee.balance_amount,
#         reverse=True
#     )[:10]

#     context = {
#         'total_fees': total_fees,
#         'total_collected': total_collected,
#         'total_pending': total_pending,
#         'collection_rate': collection_rate,

#         'paid_count': paid_count,
#         'partial_count': partial_count,
#         'pending_count': pending_count,

#         'monthly_labels': json.dumps(monthly_labels),
#         'monthly_collections': json.dumps(monthly_collections),

#         'class_labels': json.dumps(class_labels),
#         'class_collected': json.dumps(class_collected),
#         'class_pending': json.dumps(class_pending),

#         'method_labels': json.dumps(method_labels),
#         'method_amounts': json.dumps(method_amounts),

#         'recent_transactions': recent_transactions,
#         'top_defaulters': top_defaulters,
#     }

#     return render(
#         request,
#         'fees/fee_collection_report.html',
#         context
#     )


@login_required
def fee_collection_report(request):

    if not is_fee_admin(request.user):
        messages.error(
            request,
            'You are not authorized to view this report.'
        )
        return redirect('dashboard')

    from django.db.models import (
        Count,
        OuterRef,
        Subquery,
        IntegerField,
    )

    decimal_field = DecimalField(
        max_digits=14,
        decimal_places=2
    )

    zero_amount = Value(
        Decimal('0.00'),
        output_field=decimal_field
    )

    # Subquery: calculate paid amount for each student fee
    payment_total_subquery = FeePayment.objects.filter(
        student_fee=OuterRef('pk')
    ).values(
        'student_fee'
    ).annotate(
        total=Sum('amount')
    ).values('total')[:1]

    # Annotate each student fee with paid and balance amounts
    fee_records = StudentFee.objects.select_related(
        'enrollment__student',
        'enrollment__section__school_class',
        'fee_structure'
    ).annotate(
        paid_total=Coalesce(
            Subquery(
                payment_total_subquery,
                output_field=decimal_field
            ),
            zero_amount,
            output_field=decimal_field
        )
    ).annotate(
        total_fee_amount=ExpressionWrapper(
            F('fee_structure__amount') - F('discount_amount'),
            output_field=decimal_field
        )
    ).annotate(
        balance_total=ExpressionWrapper(
            F('total_fee_amount') - F('paid_total'),
            output_field=decimal_field
        )
    )

    # Financial summary
    fee_summary = fee_records.aggregate(
        total_fees=Coalesce(
            Sum('total_fee_amount'),
            zero_amount,
            output_field=decimal_field
        ),
        paid_count=Count(
            'id',
            filter=Q(balance_total__lte=0)
        ),
        partial_count=Count(
            'id',
            filter=Q(balance_total__gt=0, paid_total__gt=0)
        ),
        pending_count=Count(
            'id',
            filter=Q(balance_total__gt=0, paid_total=0)
        )
    )

    total_fees = fee_summary['total_fees']
    paid_count = fee_summary['paid_count']
    partial_count = fee_summary['partial_count']
    pending_count = fee_summary['pending_count']

    # Actual collection from payment records
    total_collected = FeePayment.objects.aggregate(
        total=Coalesce(
            Sum('amount'),
            zero_amount,
            output_field=decimal_field
        )
    )['total']

    total_pending = total_fees - total_collected

    collection_rate = (
        round((total_collected / total_fees) * 100, 1)
        if total_fees > 0 else 0
    )

    # Last 6 months collection
    today = timezone.localdate()
    current_month = today.replace(day=1)

    months = []

    for i in range(6):
        month = current_month

        for _ in range(i):
            month = (
                month - timedelta(days=1)
            ).replace(day=1)

        months.append(month)

    months.reverse()

    monthly_data = FeePayment.objects.filter(
        payment_date__gte=months[0],
        payment_date__lte=today
    ).annotate(
        month=TruncMonth('payment_date')
    ).values(
        'month'
    ).annotate(
        total=Sum('amount')
    ).order_by('month')

    monthly_dict = {
        item['month'].strftime('%Y-%m'): float(item['total'])
        for item in monthly_data
    }

    monthly_labels = [
        month.strftime('%b %Y')
        for month in months
    ]

    monthly_collections = [
        monthly_dict.get(
            month.strftime('%Y-%m'), 0
        )
        for month in months
    ]

    # Class-wise total fee
    class_fee_data = StudentFee.objects.values(
        'enrollment__section__school_class_id',
        'enrollment__section__school_class__name'
    ).annotate(
        total_fee=Sum(
            ExpressionWrapper(
                F('fee_structure__amount') - F('discount_amount'),
                output_field=decimal_field
            )
        )
    )

    # Class-wise actual collection
    class_payment_data = FeePayment.objects.values(
        'student_fee__enrollment__section__school_class_id'
    ).annotate(
        collected=Sum('amount')
    )

    class_collected_map = {
        item['student_fee__enrollment__section__school_class_id']:
        float(item['collected'])
        for item in class_payment_data
    }

    class_labels = []
    class_collected = []
    class_pending = []

    for item in class_fee_data:

        class_id = item[
            'enrollment__section__school_class_id'
        ]

        class_name = item[
            'enrollment__section__school_class__name'
        ]

        class_total = item['total_fee'] or Decimal('0.00')

        collected = Decimal(
            str(class_collected_map.get(class_id, 0))
        )

        pending = class_total - collected

        class_labels.append(class_name)
        class_collected.append(float(collected))
        class_pending.append(float(pending))

    # Payment method analysis
    payment_methods = FeePayment.objects.values(
        'payment_method'
    ).annotate(
        total=Sum('amount')
    ).order_by('payment_method')

    method_labels = [
        item['payment_method']
        for item in payment_methods
    ]

    method_amounts = [
        float(item['total'])
        for item in payment_methods
    ]

    # Recent transactions
    recent_transactions = FeePayment.objects.select_related(
        'student_fee__enrollment__student',
        'student_fee__fee_structure',
        'received_by'
    ).order_by(
        '-payment_date',
        '-created_at'
    )[:10]

    # Top 10 fee defaulters
    top_defaulters = fee_records.filter(
        balance_total__gt=0
    ).order_by(
        '-balance_total'
    )[:10]

    context = {
        'total_fees': total_fees,
        'total_collected': total_collected,
        'total_pending': total_pending,
        'collection_rate': collection_rate,

        'paid_count': paid_count,
        'partial_count': partial_count,
        'pending_count': pending_count,

        'monthly_labels': json.dumps(monthly_labels),
        'monthly_collections': json.dumps(monthly_collections),

        'class_labels': json.dumps(class_labels),
        'class_collected': json.dumps(class_collected),
        'class_pending': json.dumps(class_pending),

        'method_labels': json.dumps(method_labels),
        'method_amounts': json.dumps(method_amounts),

        'recent_transactions': recent_transactions,
        'top_defaulters': top_defaulters,
    }

    return render(
        request,
        'fees/fee_collection_report.html',
        context
    )
