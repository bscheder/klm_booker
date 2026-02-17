from django.core.management.base import BaseCommand
from django.utils import timezone
from bookingSite.models import Airport, Flights
import datetime

FLIGHTS_DATA = [
    {"departure": "LHR", "arrival": "AMS", "itinerary": ["LHR", "AMS"],                           "departure_time": datetime.datetime(2020, 5, 26,  6, 45, tzinfo=datetime.timezone.utc)},
    {"departure": "GVA", "arrival": "LHR", "itinerary": ["GVA", "AMS", "LHR"],                    "departure_time": datetime.datetime(2020, 6,  4, 11,  4, tzinfo=datetime.timezone.utc)},
    {"departure": "AAL", "arrival": "SFO", "itinerary": ["AAL", "AMS", "LHR", "JFK", "SFO"],      "departure_time": datetime.datetime(2020, 6,  6, 10,  0, tzinfo=datetime.timezone.utc)},
    {"departure": "AMS", "arrival": "LHR", "itinerary": ["AMS", "LHR"],                           "departure_time": datetime.datetime(2020, 6, 12,  8,  9, tzinfo=datetime.timezone.utc)},
    {"departure": "ATL", "arrival": "AAL", "itinerary": ["ATL", "AMS", "AAL"],                    "departure_time": datetime.datetime(2020, 6, 13, 20, 40, tzinfo=datetime.timezone.utc)},
    {"departure": "AMS", "arrival": "LHR", "itinerary": ["AMS", "CDG", "LHR"],                    "departure_time": datetime.datetime(2020, 6, 13, 20, 40, tzinfo=datetime.timezone.utc)},
    {"departure": "HAM", "arrival": "LHR", "itinerary": ["HAM", "AMS", "LHR"],                    "departure_time": datetime.datetime(2020, 6, 13, 21, 40, tzinfo=datetime.timezone.utc)},
]


class Command(BaseCommand):
    help = "Seed the Flights table with initial flight data"

    def handle(self, *args, **options):
        created_count = 0
        for data in FLIGHTS_DATA:
            Flights.objects.create(
                departure=Airport[data["departure"]].value,
                arrival=Airport[data["arrival"]].value,
                itinerary=data["itinerary"],
                departure_time=data["departure_time"],
            )
            created_count += 1
            self.stdout.write(
                f"  Created flight {data['departure']} -> {data['arrival']} "
                f"at {data['departure_time'].strftime('%b-%d %H:%M %Y')}: {data['itinerary']}"
            )

        self.stdout.write(self.style.SUCCESS(f"Successfully seeded {created_count} flights."))
