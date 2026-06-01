# pipeline/zones.py

from shapely.geometry import Point
from shapely.geometry.polygon import Polygon


STORE_ZONES = {

    "GOOD_VIBES": Polygon([
        (50, 50),
        (600, 50),
        (600, 250),
        (50, 250)
    ]),

    "DERMDOC": Polygon([
        (600, 50),
        (1200, 50),
        (1200, 250),
        (600, 250)
    ]),

    "MAKEUP": Polygon([
        (700, 250),
        (1400, 250),
        (1400, 700),
        (700, 700)
    ]),

    "BILLING": Polygon([
        (0, 0),
        (450, 800),
        (700, 800),
        (700, 0)
    ])
}


def get_zone(x, y):

    point = Point(x, y)

    for zone_name, polygon in STORE_ZONES.items():

        if polygon.contains(point):
            return zone_name

    return None