

KMH_PER_KNOT = 1.852 #kilometers per hour per knot 


def knots_to_kmh(speeds_knots):
    speed_in_kilometers = speeds_knots * KMH_PER_KNOT
    return speed_in_kilometers


speeds_knots = [90, 110, 120]
speeds_kmh = []

for speed_knots in speeds_knots:
    speed_km = knots_to_kmh(speed_knots)
    speeds_kmh.append(speed_km)
    print(speed_knots, round(speed_km, 1))
    print(speeds_kmh, len(speeds_kmh))



