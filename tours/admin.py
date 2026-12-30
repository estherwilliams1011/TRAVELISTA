from django.contrib import admin
from .models import (
    Destination,
    TourPackage,
    ItineraryDay,
    SpecialOffer,
    Booking,
    Testimonial,
    GalleryItem,
    FAQ,
    ContactInquiry,
    NewsletterSubscriber,
)


class ItineraryDayInline(admin.TabularInline):
    model = ItineraryDay
    extra = 1
    fields = ('day_number', 'title', 'meals_included', 'accommodation_note', 'description')


@admin.register(Destination)
class DestinationAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'region', 'best_season', 'starting_price', 'is_popular', 'display_order')
    list_filter = ('region', 'is_popular')
    search_fields = ('name', 'country', 'tagline')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(TourPackage)
class TourPackageAdmin(admin.ModelAdmin):
    list_display = (
        'title', 'destination', 'category', 'price', 'discount_percent',
        'duration_days', 'available_seats', 'is_featured', 'is_special_offer', 'is_active'
    )
    list_filter = ('category', 'destination', 'is_featured', 'is_special_offer', 'is_active')
    search_fields = ('title', 'destination__name', 'short_description')
    prepopulated_fields = {'slug': ('title',)}
    inlines = [ItineraryDayInline]


@admin.register(SpecialOffer)
class SpecialOfferAdmin(admin.ModelAdmin):
    list_display = ('title', 'promo_code', 'discount_percent', 'valid_until', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'promo_code')


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ('booking_reference', 'full_name', 'package', 'travel_date', 'travelers_count', 'total_price', 'status', 'created_at')
    list_filter = ('status', 'package__destination')
    search_fields = ('booking_reference', 'full_name', 'email', 'package__title')
    readonly_fields = ('booking_reference', 'created_at')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'location', 'trip_title', 'rating', 'is_featured', 'display_order')
    list_filter = ('rating', 'is_featured')


@admin.register(GalleryItem)
class GalleryItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'category', 'is_featured', 'display_order')
    list_filter = ('category', 'is_featured')


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'category', 'order', 'is_active')
    list_filter = ('category', 'is_active')


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_resolved', 'created_at')
    list_filter = ('is_resolved',)
    search_fields = ('name', 'email', 'subject', 'message')


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'created_at')
    search_fields = ('email',)
