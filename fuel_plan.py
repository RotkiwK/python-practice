LITRES_PER_US_GALLON = 3.785  # constant for converting liters to us gallons 

fule_burn_l_per_h = {"C172": 32, "PA28": 38, "DA40": 30}
legs = [
    {"AIRCRAFT": "PA28", "TIME_H": 1.5},
    {"AIRCRAFT": "C172", "TIME_H": 2.0},
    {"AIRCRAFT": "DA40", "TIME_H": 2.5},
    {"AIRCRAFT": "C172", "TIME_H": 0.75},
]


def fuel_needed_l(time_h, burn_l_per_h):
    fuel_in_l = time_h * burn_l_per_h
    return fuel_in_l


total_fuel_l = 0 
total_time_h = 0 
for leg in legs:
    aircraft_type = leg["AIRCRAFT"]
    flight_time = leg["TIME_H"]
    burn_rate_l_per_h = fule_burn_l_per_h[aircraft_type]
    fuel_used = fuel_needed_l(flight_time, burn_rate_l_per_h)
    total_time_h = total_time_h + leg["TIME_H"]
    total_fuel_l = total_fuel_l + fuel_used
    print(aircraft_type, round(fuel_used, 1))

print(round(total_fuel_l, 1))
print(total_time_h)
print(round(total_time_h/LITRES_PER_US_GALLON, 1))
print(round(total_fuel_l/total_time_h, 1))
    

