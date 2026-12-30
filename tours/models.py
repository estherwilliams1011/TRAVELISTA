import uuid
from decimal import Decimal
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.urls import reverse
from django.utils.text import slugify


class Destination(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True, blank=True)
    country = models.CharField(max_length=100)
    region = models.CharField(max_length=80, default='International')
    tagline = models.CharField(max_length=180)
    description = models.TextField()
    image_path = models.CharField(
        max_length=255,
        help_text='Static path relative to static/, e.g. tours/images/dest_kyoto.png'
    )
    best_season = models.CharField(max_length=100, default='Year-round')
    starting_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    is_popular = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['display_order', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name}, {self.country}"

    @property
    def package_count(self):
        return self.packages.filter(is_active=True).count()


class TourPackage(models.Model):
    CATEGORY_CHOICES = [
        ('luxury', 'Luxury Escape'),
        ('honeymoon', 'Honeymoon'),
        ('cultural', 'Cultural Heritage'),
        ('adventure', 'Adventure'),
        ('wellness', 'Wellness & Spa'),
        ('coastal', 'Coastal Retreat'),
    ]

    DIFFICULTY_CHOICES = [
        ('Easy', 'Easy'),
        ('Moderate', 'Moderate'),
        ('Challenging', 'Challenging'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='packages'
    )
    category = models.CharField(max_length=30, choices=CATEGORY_CHOICES, default='luxury')
    short_description = models.CharField(max_length=280)
    overview = models.TextField()
    image_path = models.CharField(max_length=255)
    gallery_paths = models.TextField(
        blank=True,
        help_text='Comma-separated static image paths for package detail gallery'
    )

    price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_percent = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0), MaxValueValidator(75)]
    )

    duration_days = models.PositiveIntegerField(default=5)
    duration_nights = models.PositiveIntegerField(default=4)
    group_size = models.CharField(max_length=50, default='Up to 12 Guests')
    difficulty_level = models.CharField(max_length=30, choices=DIFFICULTY_CHOICES, default='Easy')

    departure_city = models.CharField(max_length=120, default='New Delhi / Mumbai / International Hub')
    departure_details = models.TextField()
    travel_dates = models.CharField(
        max_length=255,
        help_text='Human-readable schedule, e.g. Jan 18, Feb 14, Mar 22, Apr 19, 2027'
    )
    next_departure_date = models.DateField(null=True, blank=True)

    accommodation = models.TextField()
    transportation = models.TextField()
    meals = models.CharField(max_length=255)
    activities = models.TextField(help_text='Newline-separated list of curated activities')

    inclusions = models.TextField(help_text='Newline-separated list of inclusions')
    exclusions = models.TextField(help_text='Newline-separated list of exclusions')

    total_seats = models.PositiveIntegerField(default=16)
    available_seats = models.PositiveIntegerField(default=12)

    rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        default=Decimal('4.90'),
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    review_count = models.PositiveIntegerField(default=24)

    offer_badge = models.CharField(max_length=60, blank=True)
    is_featured = models.BooleanField(default=True)
    is_special_offer = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-is_featured', '-discount_percent', 'title']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('package_detail', kwargs={'slug': self.slug})

    def __str__(self):
        return f"{self.title} ({self.destination.name})"

    @property
    def duration_label(self):
        return f"{self.duration_days} Days / {self.duration_nights} Nights"

    @property
    def discounted_price(self):
        if self.discount_percent > 0:
            factor = (Decimal('100') - Decimal(self.discount_percent)) / Decimal('100')
            return (self.price * factor).quantize(Decimal('0.01'))
        return self.price

    @property
    def savings_amount(self):
        return (self.price - self.discounted_price).quantize(Decimal('0.01'))

    @property
    def activities_list(self):
        return [item.strip() for item in self.activities.splitlines() if item.strip()]

    @property
    def inclusions_list(self):
        return [item.strip() for item in self.inclusions.splitlines() if item.strip()]

    @property
    def exclusions_list(self):
        return [item.strip() for item in self.exclusions.splitlines() if item.strip()]

    @property
    def gallery_list(self):
        items = [self.image_path]
        if self.gallery_paths:
            for p in self.gallery_paths.split(','):
                p = p.strip()
                if p and p not in items:
                    items.append(p)
        return items

    @property
    def travel_dates_list(self):
        return [d.strip() for d in self.travel_dates.split(',') if d.strip()]

    @property
    def seat_status(self):
        if self.available_seats == 0:
            return 'sold_out'
        if self.available_seats <= 4:
            return 'limited'
        return 'available'


class ItineraryDay(models.Model):
    package = models.ForeignKey(
        TourPackage,
        on_delete=models.CASCADE,
        related_name='itinerary_days'
    )
    day_number = models.PositiveIntegerField()
    title = models.CharField(max_length=180)
    description = models.TextField()
    meals_included = models.CharField(max_length=120, default='Breakfast')
    accommodation_note = models.CharField(max_length=180, blank=True)

    class Meta:
        ordering = ['day_number']
        unique_together = ('package', 'day_number')

    def __str__(self):
        return f"{self.package.title} — Day {self.day_number}: {self.title}"


class SpecialOffer(models.Model):
    title = models.CharField(max_length=160)
    subtitle = models.CharField(max_length=220)
    badge_text = models.CharField(max_length=60, default='Limited Offer')
    promo_code = models.CharField(max_length=32, unique=True)
    discount_percent = models.PositiveIntegerField(
        default=10,
        validators=[MinValueValidator(1), MaxValueValidator(60)]
    )
    discount_label = models.CharField(max_length=80, help_text='e.g. Save Extra 12% Off')
    valid_until = models.DateField()
    description = models.TextField()
    image_path = models.CharField(max_length=255)
    package = models.ForeignKey(
        TourPackage,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='offers'
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['valid_until', 'title']

    def __str__(self):
        return f"{self.title} ({self.promo_code})"


class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending Confirmation'),
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
    ]

    booking_reference = models.CharField(max_length=24, unique=True, editable=False)
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='travel_bookings'
    )
    package = models.ForeignKey(
        TourPackage,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    full_name = models.CharField(max_length=140)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    travel_date = models.CharField(max_length=80)
    travelers_count = models.PositiveIntegerField(
        default=1,
        validators=[MinValueValidator(1), MaxValueValidator(16)]
    )
    promo_code = models.CharField(max_length=32, blank=True)
    special_requests = models.TextField(blank=True)

    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='confirmed')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.booking_reference:
            self.booking_reference = f"TRV-{uuid.uuid4().hex[:8].upper()}"
        super().save(*args, **kwargs)

    @property
    def subtotal(self):
        return (self.unit_price * self.travelers_count).quantize(Decimal('0.01'))

    def __str__(self):
        return f"{self.booking_reference} — {self.full_name} ({self.package.title})"


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    trip_title = models.CharField(max_length=160)
    rating = models.PositiveIntegerField(
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    quote = models.TextField()
    travel_month = models.CharField(max_length=50, default='Autumn 2026')
    avatar_initials = models.CharField(max_length=4, blank=True)
    is_featured = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'id']

    def save(self, *args, **kwargs):
        if not self.avatar_initials and self.name:
            parts = self.name.split()
            self.avatar_initials = ''.join(p[0].upper() for p in parts[:2])
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} — {self.trip_title}"


class GalleryItem(models.Model):
    CATEGORY_CHOICES = [
        ('Coastal', 'Coastal'),
        ('Mountains', 'Mountains'),
        ('Culture', 'Culture'),
        ('Sanctuaries', 'Sanctuaries'),
        ('Safari', 'Safari'),
    ]

    title = models.CharField(max_length=140)
    location = models.CharField(max_length=120)
    category = models.CharField(max_length=40, choices=CATEGORY_CHOICES, default='Coastal')
    image_path = models.CharField(max_length=255)
    caption = models.CharField(max_length=260, blank=True)
    is_featured = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'id']

    def __str__(self):
        return f"{self.title} ({self.location})"


class FAQ(models.Model):
    question = models.CharField(max_length=280)
    answer = models.TextField()
    category = models.CharField(max_length=80, default='Booking & Planning')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'FAQ'
        verbose_name_plural = 'FAQs'

    def __str__(self):
        return self.question


class ContactInquiry(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=180, default='Bespoke Trip Inquiry')
    message = models.TextField()
    is_resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Contact inquiries'

    def __str__(self):
        return f"{self.name} — {self.subject}"


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.email
