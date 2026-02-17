from rest_framework import serializers
from .models import Flights, bookings, Airport


class FlightSerializer(serializers.ModelSerializer):
    departure_code = serializers.SerializerMethodField()
    arrival_code = serializers.SerializerMethodField()

    class Meta:
        model = Flights
        fields = ['id', 'departure_code', 'departure_time', 'arrival_code', 'itinerary']

    def get_departure_code(self, obj):
        return Airport(obj.departure).name

    def get_arrival_code(self, obj):
        return Airport(obj.arrival).name


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = bookings
        fields = ['id', 'pax_name', 'fligth', 'arrival']

    def validate(self, data):
        flight = data.get('fligth')
        arrival = data.get('arrival')
        if flight and arrival and arrival not in flight.itinerary:
            raise serializers.ValidationError(
                {'arrival': f"'{arrival}' is not a valid stop on this flight's itinerary."}
            )
        return data


class BookingDetailSerializer(serializers.ModelSerializer):
    departure = serializers.SerializerMethodField()
    arrival = serializers.SerializerMethodField()
    departure_time = serializers.SerializerMethodField()
    itinerary = serializers.SerializerMethodField()

    class Meta:
        model = bookings
        fields = ['id', 'pax_name', 'departure', 'arrival', 'departure_time', 'itinerary']

    def get_departure(self, obj):
        return Airport(obj.fligth.departure).name

    def get_arrival(self, obj):
        return obj.arrival

    def get_departure_time(self, obj):
        return obj.fligth.departure_time

    def get_itinerary(self, obj):
        return obj.fligth.itinerary
