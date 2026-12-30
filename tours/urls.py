from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('packages/', views.package_list_view, name='package_list'),
    path('packages/<slug:slug>/', views.package_detail_view, name='package_detail'),
    path('booking/<str:reference>/', views.booking_confirmation_view, name='booking_confirmation'),
    path('api/validate-promo/', views.validate_promo_view, name='validate_promo'),
    path('contact/submit/', views.contact_submit_view, name='contact_submit'),
    path('newsletter/subscribe/', views.newsletter_subscribe_view, name='newsletter_subscribe'),
]
