from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from tours.models import Booking, TourPackage


def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirm_password', '')

        if not username or not email or not password:
            messages.error(request, 'All fields are required.')
            return redirect('register')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists.')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email is already registered.')
            return redirect('register')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        user.save()
        messages.success(request, 'Registration successful! Please log in.')
        return redirect('login')

    return render(request, 'accounts/register.html')


def login_view(request):
    next_url = request.GET.get('next', '') or request.POST.get('next', '')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if next_url and url_has_allowed_host_and_scheme(next_url, allowed_hosts={request.get_host()}):
                return redirect(next_url)
            return redirect('dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('login')

    return render(request, 'accounts/login.html', {'next': next_url})


@login_required(login_url='login')
def dashboard_view(request):
    bookings = (
        Booking.objects.filter(user=request.user)
        .select_related('package', 'package__destination')
        .order_by('-created_at')
    )
    confirmed_bookings = [b for b in bookings if b.status == 'confirmed']
    recommended_packages = (
        TourPackage.objects.filter(is_active=True, is_featured=True)
        .select_related('destination')[:3]
    )
    context = {
        'bookings': bookings,
        'total_bookings': len(bookings),
        'confirmed_count': len(confirmed_bookings),
        'total_guests': sum(b.travelers_count for b in confirmed_bookings),
        'recommended_packages': recommended_packages,
    }
    return render(request, 'accounts/dashboard.html', context)


@login_required(login_url='login')
@require_POST
def cancel_booking_view(request, booking_id):
    with transaction.atomic():
        booking = get_object_or_404(
            Booking.objects.select_for_update().select_related('package'),
            pk=booking_id,
            user=request.user,
        )
        if booking.status == 'cancelled':
            messages.info(request, 'This reservation is already cancelled.')
        else:
            pkg = TourPackage.objects.select_for_update().get(pk=booking.package_id)
            pkg.available_seats += booking.travelers_count
            pkg.save(update_fields=['available_seats'])
            booking.status = 'cancelled'
            booking.save(update_fields=['status'])
            messages.success(
                request,
                f'Booking {booking.booking_reference} has been cancelled and {booking.travelers_count} seat(s) were released.'
            )
    return redirect('dashboard')


def logout_view(request):
    logout(request)
    return redirect('login')
