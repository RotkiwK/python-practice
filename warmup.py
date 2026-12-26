KMH_PER_KNOT = 1.852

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
    distance = leg["DISTANCE_NM"]
    speed = cruise_speeds_kt[aircraft]

    time_of_this_flight = flight_time_h(distance, speed)
    total_time_h = total_time_h + time_of_this_flight
    print(aircraft, round(time_of_this_flight, 2))

print(round(total_time_h, 2), round(cruise_speeds_kt["A320"] * KMH_PER_KNOT, 1))





