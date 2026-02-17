from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Flights, bookings, Airport
from .serializers import FlightSerializer, BookingSerializer, BookingDetailSerializer


def booking_form(request):
    return render(request, 'bookingSite/booking.html')


class FlightListView(generics.ListAPIView):
    queryset = Flights.objects.all()
    serializer_class = FlightSerializer


class FlightArrivalsView(APIView):
    def get(self, request, pk):
        try:
            flight = Flights.objects.get(pk=pk)
        except Flights.DoesNotExist:
            return Response({'error': 'Flight not found'}, status=status.HTTP_404_NOT_FOUND)

        itinerary = flight.itinerary
        valid_arrivals = itinerary[1:] if len(itinerary) > 1 else []

        return Response({
            'flight_id': pk,
            'itinerary': itinerary,
            'valid_arrivals': valid_arrivals,
        })


class BookingCreateView(generics.CreateAPIView):
    queryset = bookings.objects.all()
    serializer_class = BookingSerializer


def booking_list_view(request, name=None, code=None, filter_type=None):
    qs = bookings.objects.select_related('fligth').all()

    if name:
        qs = qs.filter(pax_name__iexact=name)
    elif filter_type and code:
        if filter_type == 'departure':
            try:
                airport_val = Airport[code.upper()].value
                qs = qs.filter(fligth__departure=airport_val)
            except KeyError:
                qs = bookings.objects.none()
        elif filter_type == 'arrival':
            qs = qs.filter(arrival__iexact=code)

    serializer = BookingDetailSerializer(qs, many=True)
    return render(request, 'bookingSite/booking_list.html', {
        'bookings': serializer.data,
        'filter_type': filter_type or ('name' if name else None),
        'filter_value': name or code,
    })


def booking_follow_view(request, airport1, airport2):
    a1 = airport1.upper()
    a2 = airport2.upper()

    matching_flight_ids = [
        f.id for f in Flights.objects.all()
        if any(
            f.itinerary[i] == a1 and f.itinerary[i + 1] == a2
            for i in range(len(f.itinerary) - 1)
        )
    ]

    qs = bookings.objects.select_related('fligth').filter(fligth_id__in=matching_flight_ids)
    serializer = BookingDetailSerializer(qs, many=True)
    return render(request, 'bookingSite/booking_list.html', {
        'bookings': serializer.data,
        'filter_type': 'follow',
        'filter_value': f'{a1} → {a2}',
    })
