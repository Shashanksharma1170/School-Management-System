from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .forms import ExpenseForm
from .models import Expense

from django.db.models import Sum, Q
from django.db.models.functions import Coalesce
from django.db.models import DecimalField
from decimal import Decimal
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator
import csv
from django.http import HttpResponse
# from django.core.paginator import Paginator

def is_expense_admin(user):
    return user.is_superuser or user.role in ['ADMIN', 'PRINCIPAL']


@login_required
def create_expense(request):

    if not is_expense_admin(request.user):
        messages.error(request, 'You are not authorized to add expenses.')
        return redirect('dashboard')

    if request.method == 'POST':
        form = ExpenseForm(request.POST)

        if form.is_valid():
            expense = form.save(commit=False)
            expense.created_by = request.user
            expense.save()

            messages.success(request, 'Expense added successfully!')
            return redirect('expense_list')

    else:
        form = ExpenseForm()

    return render(request, 'expenses/create_expense.html', {
        'form': form
    })


# @login_required
# def expense_list(request):

#     if not is_expense_admin(request.user):
#         messages.error(request, 'You are not authorized to view expenses.')
#         return redirect('dashboard')

#     expenses = Expense.objects.all().order_by(
#         '-expense_date', '-created_at'
#     )

#     # Search
#     search_query = request.GET.get('search', '').strip()

#     if search_query:
#         expenses = expenses.filter(
#             Q(title__icontains=search_query) |
#             Q(vendor_name__icontains=search_query) |
#             Q(invoice_number__icontains=search_query)
#         )

#     # Category filter
#     selected_category = request.GET.get('category', '')

#     if selected_category:
#         expenses = expenses.filter(category=selected_category)

#     # Payment status filter
#     selected_status = request.GET.get('status', '')

    

#     if selected_status:
#         expenses = expenses.filter(payment_status=selected_status)

#     # Summary based on filtered records
#     summary = expenses.aggregate(
#         total=Coalesce(
#             Sum('amount'),
#             Decimal('0.00'),
#             output_field=DecimalField(max_digits=14, decimal_places=2)
#         )
#     )

#     paid_total = expenses.filter(
#         payment_status='PAID'
#     ).aggregate(
#         total=Coalesce(
#             Sum('amount'),
#             Decimal('0.00'),
#             output_field=DecimalField(max_digits=14, decimal_places=2)
#         )
#     )['total']

#     pending_total = expenses.filter(
#         payment_status='PENDING'
#     ).aggregate(
#         total=Coalesce(
#             Sum('amount'),
#             Decimal('0.00'),
#             output_field=DecimalField(max_digits=14, decimal_places=2)
#         )
#     )['total']



@login_required
def expense_list(request):

    if not is_expense_admin(request.user):
        messages.error(request, 'You are not authorized to view expenses.')
        return redirect('dashboard')

    expenses = Expense.objects.all().order_by(
        '-expense_date', '-created_at'
    )

    # Search filter
    search_query = request.GET.get('search', '').strip()

    if search_query:
        expenses = expenses.filter(
            Q(title__icontains=search_query) |
            Q(vendor_name__icontains=search_query) |
            Q(invoice_number__icontains=search_query)
        )

    # Category filter
    selected_category = request.GET.get('category', '')

    if selected_category:
        expenses = expenses.filter(category=selected_category)

    # Payment status filter
    selected_status = request.GET.get('status', '')

    if selected_status:
        expenses = expenses.filter(payment_status=selected_status)

    # Date range filter
    start_date = request.GET.get('start_date', '')
    end_date = request.GET.get('end_date', '')

    if start_date:
        expenses = expenses.filter(expense_date__gte=start_date)

    if end_date:
        expenses = expenses.filter(expense_date__lte=end_date)

    # Summary based on filtered records
    summary = expenses.aggregate(
        total=Coalesce(
            Sum('amount'),
            Decimal('0.00'),
            output_field=DecimalField(max_digits=14, decimal_places=2)
        )
    )

    paid_total = expenses.filter(
        payment_status='PAID'
    ).aggregate(
        total=Coalesce(
            Sum('amount'),
            Decimal('0.00'),
            output_field=DecimalField(max_digits=14, decimal_places=2)
        )
    )['total']

    pending_total = expenses.filter(
        payment_status='PENDING'
    ).aggregate(
        total=Coalesce(
            Sum('amount'),
            Decimal('0.00'),
            output_field=DecimalField(max_digits=14, decimal_places=2)
        )
    )['total']

    # Pagination: 10 expenses per page
    paginator = Paginator(expenses, 10)

    page_number = request.GET.get('page')

    page_obj = paginator.get_page(page_number)

    # Render template
    return render(request, 'expenses/expense_list.html', {
        'expenses': page_obj,
        'page_obj': page_obj,

        'total_expenses': summary['total'],
        'paid_total': paid_total,
        'pending_total': pending_total,

        'search_query': search_query,
        'selected_category': selected_category,
        'selected_status': selected_status,

        'start_date': start_date,
        'end_date': end_date,

        'category_choices': Expense.CATEGORY_CHOICES,
    })



# Pagination: 10 expenses per page
    paginator = Paginator(expenses, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'expenses/expense_list.html', {
        # 'expenses': expenses,
        'expenses': page_obj,
        'page_obj': page_obj,
        'total_expenses': summary['total'],
        'paid_total': paid_total,
        'pending_total': pending_total,
        'search_query': search_query,
        'selected_category': selected_category,
        'selected_status': selected_status,
        'category_choices': Expense.CATEGORY_CHOICES,
    })


from django.db.models import Sum
from django.db.models.functions import TruncMonth
import json


@login_required
def expense_report(request):

    if not is_expense_admin(request.user):
        messages.error(request, 'You are not authorized to view expense reports.')
        return redirect('dashboard')

    # Category-wise expense
    category_data = (
        Expense.objects
        .values('category')
        .annotate(total=Sum('amount'))
        .order_by('-total')
    )

    category_labels = [
        dict(Expense.CATEGORY_CHOICES).get(item['category'], item['category'])
        for item in category_data
    ]

    category_amounts = [
        float(item['total']) for item in category_data
    ]

    # Monthly expense for last 6 months
    monthly_data = (
        Expense.objects
        .annotate(month=TruncMonth('expense_date'))
        .values('month')
        .annotate(total=Sum('amount'))
        .order_by('month')
    )

    monthly_labels = [
        item['month'].strftime('%b %Y')
        for item in monthly_data
    ]

    monthly_amounts = [
        float(item['total']) for item in monthly_data
    ]

    context = {
        'category_labels': json.dumps(category_labels),
        'category_amounts': json.dumps(category_amounts),
        'monthly_labels': json.dumps(monthly_labels),
        'monthly_amounts': json.dumps(monthly_amounts),
    }

    return render(request, 'expenses/expense_report.html', context)


from fees.models import FeePayment
from django.db.models.functions import TruncMonth
from datetime import datetime

@login_required
def financial_dashboard(request):

    if not is_expense_admin(request.user):
        messages.error(request, 'You are not authorized to view financial reports.')
        return redirect('dashboard')

    # Total fee collection
    total_collection = (
        FeePayment.objects.aggregate(total=Sum('amount'))['total'] or 0
    )

    # Total paid expenses
    total_expenses = (
        Expense.objects.filter(payment_status='PAID')
        .aggregate(total=Sum('amount'))['total'] or 0
    )

    # Net cash surplus
    net_surplus = total_collection - total_expenses

    # Monthly fee collection
    fee_data = (
        FeePayment.objects
        .annotate(month=TruncMonth('payment_date'))
        .values('month')
        .annotate(total=Sum('amount'))
        .order_by('month')
    )

    # Monthly paid expenses
    expense_data = (
        Expense.objects.filter(payment_status='PAID')
        .annotate(month=TruncMonth('expense_date'))
        .values('month')
        .annotate(total=Sum('amount'))
        .order_by('month')
    )

    fee_months = {
        item['month'].strftime('%Y-%m'): float(item['total'])
        for item in fee_data
    }

    expense_months = {
        item['month'].strftime('%Y-%m'): float(item['total'])
        for item in expense_data
    }

    all_months = sorted(set(fee_months) | set(expense_months))

    monthly_labels = [
        datetime.strptime(month, '%Y-%m').strftime('%b %Y')
        for month in all_months
    ]

    monthly_collections = [
        fee_months.get(month, 0) for month in all_months
    ]

    monthly_expenses = [
        expense_months.get(month, 0) for month in all_months
    ]

    context = {
        'total_collection': total_collection,
        'total_expenses': total_expenses,
        'net_surplus': net_surplus,
        'monthly_labels': json.dumps(monthly_labels),
        'monthly_collections': json.dumps(monthly_collections),
        'monthly_expenses': json.dumps(monthly_expenses),
    }

    return render(request, 'expenses/financial_dashboard.html', context)


@login_required
def edit_expense(request, expense_id):

    if not is_expense_admin(request.user):
        messages.error(request, 'You are not authorized to edit expenses.')
        return redirect('dashboard')

    expense = get_object_or_404(Expense, id=expense_id)

    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)

        if form.is_valid():
            form.save()
            messages.success(request, 'Expense updated successfully!')
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)

    return render(request, 'expenses/create_expense.html', {
        'form': form,
        'is_edit': True,
    })


@login_required
def delete_expense(request, expense_id):

    if not is_expense_admin(request.user):
        messages.error(request, 'You are not authorized to delete expenses.')
        return redirect('dashboard')

    expense = get_object_or_404(Expense, id=expense_id)

    if request.method == 'POST':
        expense.delete()
        messages.success(request, 'Expense deleted successfully!')

    return redirect('expense_list')


@login_required
def export_expenses(request):

    if not is_expense_admin(request.user):
        messages.error(request, 'You are not authorized to export expenses.')
        return redirect('dashboard')

    response = HttpResponse(content_type='text/csv; charset=utf-8')
    response['Content-Disposition'] = 'attachment; filename="school_expenses.csv"'

    # Excel UTF-8 support
    response.write('\ufeff')

    writer = csv.writer(response)

    # CSV headings
    writer.writerow([
        'Expense Title',
        'Category',
        'Amount',
        'Expense Date',
        'Vendor',
        'Payment Method',
        'Payment Status',
        'Invoice Number',
        'Description'
    ])

    expenses = Expense.objects.all().order_by('-expense_date')

    for expense in expenses:
        writer.writerow([
            expense.title,
            expense.get_category_display(),
            expense.amount,
            expense.expense_date,
            expense.vendor_name,
            expense.get_payment_method_display(),
            expense.get_payment_status_display(),
            expense.invoice_number,
            expense.description
        ])

    return response

