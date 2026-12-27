from django.db.models import Q
from django.utils import timezone
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Notice
from .forms import NoticeForm


def can_manage_notices(user):
    return (
        user.is_authenticated
        and (
            user.is_superuser
            or user.role in ['ADMIN', 'PRINCIPAL']
        )
    )


@login_required
def create_notice(request):

    if not can_manage_notices(request.user):
        messages.error(
            request,
            'You are not authorized to publish notices.'
        )
        return redirect('dashboard')

    if request.method == 'POST':

        form = NoticeForm(request.POST, request.FILES)

        if form.is_valid():

            notice = form.save(commit=False)
            notice.published_by = request.user
            notice.save()

            messages.success(
                request,
                'Notice published successfully!'
            )

            return redirect('notice_list')

    else:
        form = NoticeForm()

    return render(
        request,
        'notices/create_notice.html',
        {'form': form}
    )



@login_required
def notice_list(request):

    user = request.user

    notices = Notice.objects.select_related(
        'published_by'
    )

    # Admin and Principal can see all notices.
    if not can_manage_notices(user):

        audience_map = {
            'TEACHERS': 'TEACHERS',
            'STUDENT': 'STUDENTS',
            'PARENT': 'PARENTS',
            'STAFF': 'STAFF',
        }

        user_audience = audience_map.get(user.role)

        if not user_audience:
            messages.error(request, 'You are not authorized.')
            return redirect('dashboard')

        today = timezone.localdate()

        notices = notices.filter(
            is_active=True
        ).filter(
            Q(expiry_date__isnull=True) |
            Q(expiry_date__gte=today)
        ).filter(
            Q(audience='ALL') |
            Q(audience=user_audience)
        )

    return render(
        request,
        'notices/notice_list.html',
        {
            'notices': notices,
        }
    )
