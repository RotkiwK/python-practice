KMH_PER_KNOT = 1.852  # kilometers per hour per knot


def knots_to_kmh(speed_knot):
    speed_kmh = speed_knot * KMH_PER_KNOT
    return speed_kmh


speeds_knots = [90, 110, 120]
speeds_kmh = []

for speed_knots in speeds_knots:
    speed_kmh = knots_to_kmh(speed_knots)
    speeds_kmh.append(speed_kmh)
    print(speed_knots, round(speed_kmh, 1))

print(speeds_kmh, len(speeds_kmh))