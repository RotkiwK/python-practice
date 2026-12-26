KMH_PER_KNOT = 1.852  # constant for converting knots to kilometer per hour

cruise_speeds_kt = {"C172": 110, "PA28": 120, "A320": 450}

legs = [
    {"AIRCRAFT": "C172", "DISTANCE_NM": 220},
    {"AIRCRAFT": "PA28", "DISTANCE_NM": 180},
    {"AIRCRAFT": "A320", "DISTANCE_NM": 900},
]


def flight_time_h(distance_nm, speed_kt):
    time_in_hours = distance_nm / speed_kt
    return time_in_hours


total_time_h = 0
for leg in legs:
    aircraft = leg["AIRCRAFT"]
    distance_in_nm = leg["DISTANCE_NM"]
    speed_in_kt = cruise_speeds_kt[aircraft]

    time_of_this_flight_in_h = flight_time_h(distance_in_nm, speed_in_kt)
    total_time_h = total_time_h + time_of_this_flight_in_h
    print(aircraft, round(time_of_this_flight_in_h, 2))

print(round(total_time_h, 2))
print(round(cruise_speeds_kt["A320"] * KMH_PER_KNOT, 1))