from django.shortcuts import render
from django.contrib.gis.geos import Point
from django.contrib.gis.db.models.functions import Distance
from .models import Location

BELFAST = Point(-5.93, 54.60, srid=4326)

def index(request):
    if not Location.objects.exists():
        Location.objects.bulk_create([
            Location(name='Belfast', point=BELFAST),
            Location(name='Dublin', point=Point(-6.26, 53.35, srid=4326)),
            Location(name='London', point=Point(-0.12, 51.51, srid=4326)),
        ])
    locations = Location.objects.annotate(distance=Distance('point', BELFAST)).order_by('distance')
    return render(request, 'index.html', {'locations': locations})
