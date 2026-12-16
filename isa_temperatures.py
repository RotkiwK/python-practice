SEA_LEVEL_TEMP_C = 15 
LAPSE_RATE_C_PRE_1000_FT = 2


def isa_temperature_c(altitude_ft):
    temp_c = SEA_LEVEL_TEMP_C - 2 * (altitude_ft / 1000)
    return temp_c


def celsius_to_fahrenhit(temp_c):
    temp_fahr = temp_c * 9 / 5 + 32
    return temp_fahr


altitudes_ft = [0, 3000, 5000, 10000]
temps_c = []

for altitude_ft in altitudes_ft:
    temp_c = isa_temperature_c(altitude_ft)
    temps_c.append(temp_c)
    print(altitude_ft, round(temp_c, 1), round(celsius_to_fahrenhit(temp_c), 1))

print(temps_c, len(temps_c))