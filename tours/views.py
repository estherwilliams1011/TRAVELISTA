from decimal import Decimal
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction
from django.db.models import Q
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_POST
from django.urls import reverse

from .models import (
    Destination,
    TourPackage,
    SpecialOffer,
    Booking,
    Testimonial,
    GalleryItem,
    FAQ,
    ContactInquiry,
    NewsletterSubscriber,
)


def _active_promo(code, package=None):
    """Return active SpecialOffer matching code (and optional package scope), or None."""
    if not code:
        return None
    clean_code = code.strip().upper()
    today = timezone.localdate()
    offer = SpecialOffer.objects.filter(
        promo_code__iexact=clean_code,
        is_active=True,
        valid_until__gte=today,
    ).first()
    if not offer:
        return None
    if offer.package_id and package and offer.package_id != package.id:
        return None
    return offer


def home_view(request):
    destinations = Destination.objects.filter(is_popular=True).order_by('display_order', 'name')[:6]
    featured_packages = (
        TourPackage.objects.filter(is_active=True, is_featured=True)
        .select_related('destination')
        .prefetch_related('itinerary_days')
        .order_by('-discount_percent', 'title')[:6]
    )
    special_offers = (
        SpecialOffer.objects.filter(is_active=True, valid_until__gte=timezone.localdate())
        .select_related('package', 'package__destination')[:3]
    )
    testimonials = Testimonial.objects.filter(is_featured=True)[:6]
    gallery_items = GalleryItem.objects.filter(is_featured=True)[:9]
    gallery_categories = sorted(set(g.category for g in gallery_items))
    faqs = FAQ.objects.filter(is_active=True)[:8]
    all_destinations = Destination.objects.all().order_by('name')

    context = {
        'destinations': destinations,
        'all_destinations': all_destinations,
        'featured_packages': featured_packages,
        'special_offers': special_offers,
        'testimonials': testimonials,
        'gallery_items': gallery_items,
        'gallery_categories': gallery_categories,
        'faqs': faqs,
        'category_choices': TourPackage.CATEGORY_CHOICES,
        'stats': {
            'destinations': Destination.objects.count(),
            'packages': TourPackage.objects.filter(is_active=True).count(),
            'guests': '14,800+',
            'rating': '4.9',
        },
    }
    return render(request, 'tours/home.html', context)


def package_list_view(request):
    packages = TourPackage.objects.filter(is_active=True).select_related('destination')

    query = request.GET.get('q', '').strip()
    dest_slug = request.GET.get('destination', '').strip()
    category = request.GET.get('category', '').strip()
    offer_only = request.GET.get('offer', '').strip()
    sort_by = request.GET.get('sort', 'featured').strip()

    if query:
        packages = packages.filter(
            Q(title__icontains=query)
            | Q(destination__name__icontains=query)
            | Q(destination__country__icontains=query)
            | Q(short_description__icontains=query)
            | Q(activities__icontains=query)
        )
    if dest_slug:
        packages = packages.filter(destination__slug=dest_slug)
    if category:
        packages = packages.filter(category=category)
    if offer_only in ('1', 'true', 'yes'):
        packages = packages.filter(Q(is_special_offer=True) | Q(discount_percent__gt=0))

    if sort_by == 'price_asc':
        packages = sorted(packages, key=lambda p: p.discounted_price)
    elif sort_by == 'price_desc':
        packages = sorted(packages, key=lambda p: p.discounted_price, reverse=True)
    elif sort_by == 'discount':
        packages = packages.order_by('-discount_percent', 'title')
    elif sort_by == 'duration':
        packages = packages.order_by('duration_days', 'title')
    else:
        packages = packages.order_by('-is_featured', '-discount_percent', 'title')

    context = {
        'packages': packages,
        'package_count': len(packages) if isinstance(packages, list) else packages.count(),
        'all_destinations': Destination.objects.all().order_by('name'),
        'category_choices': TourPackage.CATEGORY_CHOICES,
        'selected_query': query,
        'selected_destination': dest_slug,
        'selected_category': category,
        'selected_offer': offer_only,
        'selected_sort': sort_by,
        'active_destination': Destination.objects.filter(slug=dest_slug).first() if dest_slug else None,
    }
    return render(request, 'tours/packages.html', context)


def package_detail_view(request, slug):
    package = get_object_or_404(
        TourPackage.objects.select_related('destination').prefetch_related('itinerary_days'),
        slug=slug,
        is_active=True,
    )
    prefill_promo = request.GET.get('promo', '').strip().upper()

    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        travel_date = request.POST.get('travel_date', '').strip()
        special_requests = request.POST.get('special_requests', '').strip()
        promo_code = request.POST.get('promo_code', '').strip().upper()

        try:
            travelers_count = int(request.POST.get('travelers_count', '1'))
        except ValueError:
            travelers_count = 0

        if not full_name or not email or not phone or not travel_date:
            messages.error(request, 'Please complete all required traveler and departure fields.')
            return redirect(f"{package.get_absolute_url()}#book-now")

        if travelers_count < 1:
            messages.error(request, 'Please select at least 1 traveler.')
            return redirect(f"{package.get_absolute_url()}#book-now")

        with transaction.atomic():
            locked_pkg = TourPackage.objects.select_for_update().get(pk=package.pk)
            if travelers_count > locked_pkg.available_seats:
                messages.error(
                    request,
                    f'Only {locked_pkg.available_seats} seat(s) remain for this departure. '
                    'Please adjust your traveler count or contact our concierge.'
                )
                return redirect(f"{package.get_absolute_url()}#book-now")

            unit_price = locked_pkg.discounted_price
            subtotal = (unit_price * travelers_count).quantize(Decimal('0.01'))
            discount_amount = Decimal('0.00')
            applied_code = ''

            if promo_code:
                offer = _active_promo(promo_code, locked_pkg)
                if offer:
                    discount_amount = (
                        subtotal * Decimal(offer.discount_percent) / Decimal('100')
                    ).quantize(Decimal('0.01'))
                    applied_code = offer.promo_code
                else:
                    messages.warning(
                        request,
                        f'Promo code "{promo_code}" is not active or does not apply to this package. '
                        'Your booking was placed at the standard package rate.'
                    )

            total_price = (subtotal - discount_amount).quantize(Decimal('0.01'))

            booking = Booking.objects.create(
                user=request.user if request.user.is_authenticated else None,
                package=locked_pkg,
                full_name=full_name,
                email=email,
                phone=phone,
                travel_date=travel_date,
                travelers_count=travelers_count,
                promo_code=applied_code,
                special_requests=special_requests,
                unit_price=unit_price,
                discount_amount=discount_amount,
                total_price=total_price,
                status='confirmed',
            )

            locked_pkg.available_seats -= travelers_count
            locked_pkg.save(update_fields=['available_seats'])

        messages.success(
            request,
            f'Reservation confirmed! Your booking reference is {booking.booking_reference}.'
        )
        return redirect('booking_confirmation', reference=booking.booking_reference)

    related_packages = (
        TourPackage.objects.filter(is_active=True)
        .exclude(pk=package.pk)
        .select_related('destination')[:3]
    )
    applicable_offers = SpecialOffer.objects.filter(
        is_active=True,
        valid_until__gte=timezone.localdate(),
    ).filter(Q(package=package) | Q(package__isnull=True))[:2]

    context = {
        'package': package,
        'itinerary': package.itinerary_days.all(),
        'related_packages': related_packages,
        'applicable_offers': applicable_offers,
        'prefill_promo': prefill_promo,
        'initial_name': (
            request.user.get_full_name() or request.user.username
            if request.user.is_authenticated else ''
        ),
        'initial_email': request.user.email if request.user.is_authenticated else '',
    }
    return render(request, 'tours/package_detail.html', context)


def booking_confirmation_view(request, reference):
    booking = get_object_or_404(
        Booking.objects.select_related('package', 'package__destination'),
        booking_reference=reference,
    )
    return render(request, 'tours/booking_confirmation.html', {'booking': booking})


def validate_promo_view(request):
    code = request.GET.get('code', '').strip().upper()
    slug = request.GET.get('package', '').strip()
    package = TourPackage.objects.filter(slug=slug).first() if slug else None
    offer = _active_promo(code, package)
    if not offer:
        return JsonResponse({
            'valid': False,
            'message': 'Code not found, expired, or not eligible for this package.'
        })
    return JsonResponse({
        'valid': True,
        'promo_code': offer.promo_code,
        'discount_percent': offer.discount_percent,
        'label': offer.discount_label,
        'message': f'{offer.promo_code} applied — extra {offer.discount_percent}% off!'
    })


@require_POST
def contact_submit_view(request):
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    phone = request.POST.get('phone', '').strip()
    subject = request.POST.get('subject', '').strip() or 'Bespoke Trip Inquiry'
    message_text = request.POST.get('message', '').strip()

    if not name or not email or not message_text:
        messages.error(request, 'Please fill in your name, email, and message before sending.')
    else:
        ContactInquiry.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message_text,
        )
        messages.success(
            request,
            'Thank you for reaching out to TRAVELISTA. A travel specialist will respond within 24 hours.'
        )

    return redirect(f"{reverse('home')}#contact")


@require_POST
def newsletter_subscribe_view(request):
    email = request.POST.get('email', '').strip().lower()
    if not email or '@' not in email:
        messages.error(request, 'Please enter a valid email address.')
    elif NewsletterSubscriber.objects.filter(email=email).exists():
        messages.info(request, 'You are already subscribed to TRAVELISTA Private Dispatches.')
    else:
        NewsletterSubscriber.objects.create(email=email)
        messages.success(request, 'Welcome to TRAVELISTA! Your inbox will now receive seasonal privileges.')

    return redirect(f"{reverse('home')}#footer")
