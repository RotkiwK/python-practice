import pandas as pd

METRES_PER_FOOT = 0.3048  # metrs per foot


def feet_to_metres(length_ft):
    length_m = length_ft * METRES_PER_FOOT
    return length_m


airports = [
    {"CODE": "KLAX", "ELEVATION_FT": 128},
    {"CODE": "KDEN", "ELEVATION_FT": 5434},
    {"CODE": "EPWA", "ELEVATION_FT": 362},
]

df = pd.DataFrame(airports)

df["ELEVATION_M"] = feet_to_metres(df["ELEVATION_FT"])

print(df.round(1))
print(len(df))