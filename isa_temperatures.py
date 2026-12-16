SEA_LEVEL_TEMP_C = 15  # degrees Celsius at sea level
LAPSE_RATE_C_PER_1000_FT = 2  # degrees per 1,000 feet


def isa_temperature_c(altitude_ft):
    temp_c = SEA_LEVEL_TEMP_C - LAPSE_RATE_C_PER_1000_FT * (altitude_ft / 1000)
    return temp_c


def celsius_to_fahrenheit(temp_c):
    temp_fahr = temp_c * 9 / 5 + 32
    return temp_fahr


altitudes_ft = [0, 3000, 5000, 10000]
temps_c = []

for altitude_ft in altitudes_ft:
    temp_c = isa_temperature_c(altitude_ft)
    temps_c.append(temp_c)
    print(altitude_ft, round(temp_c, 1), round(celsius_to_fahrenheit(temp_c), 1))

print(temps_c, len(temps_c))