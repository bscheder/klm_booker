from django.db import models
from enum import IntEnum  

class Airport(IntEnum):
    AAL = 1
    AMS = 2
    ATL = 3
    CDG = 4
    GVA = 5
    HAM = 6
    JFK = 7
    LHR = 8
    SFO = 9

def default_itinerary() -> list:
    return ['LHR', 'AMS']


class Flights(models.Model):
    departure = models.IntegerField(default=1)
    departure_time = models.DateTimeField(null=True)
    arrival = models.IntegerField(default=2)
    itinerary = models.JSONField(null=False, default=default_itinerary)

class bookings(models.Model):
    pax_name = models.CharField(null=False)
    fligth = models.ForeignKey(Flights, on_delete=models.CASCADE)
    arrival = models.CharField(max_length=3, null=True)

    @property
    def itinerary(self):
        return self.fligth.itinerary

    @property
    def departure(self):
        return self.fligth.departure

    @property
    def departure_time(self):
        return self.fligth.departure_time