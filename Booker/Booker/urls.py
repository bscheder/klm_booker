from django.contrib import admin
from django.urls import path
from bookingSite import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.booking_form, name='booking_form'),
    path('api/flights/', views.FlightListView.as_view(), name='flight_list'),
    path('api/flights/<int:pk>/arrivals/', views.FlightArrivalsView.as_view(), name='flight_arrivals'),
    path('api/bookings/', views.BookingCreateView.as_view(), name='booking_create'),
    path('select/', views.booking_list_view, name='booking_list'),
    path('select/departure/<str:code>/', views.booking_list_view, {'filter_type': 'departure'}, name='booking_by_departure'),
    path('select/arrival/<str:code>/', views.booking_list_view, {'filter_type': 'arrival'}, name='booking_by_arrival'),
    path('select/follow/<str:airport1>/<str:airport2>/', views.booking_follow_view, name='booking_follow'),
    path('select/<str:name>/', views.booking_list_view, name='booking_by_name'),
]
