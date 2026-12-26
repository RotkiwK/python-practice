import pandas as pd

METRES_PER_FOOT = 0.3048  # meters per foot


def feet_to_metres(length_ft):
    length_m = length_ft * METRES_PER_FOOT
    return length_m


airports = [
    {"CODE": "KLAX", "ELEVATION_FT": 128},
    {"CODE": "KDEN", "ELEVATION_FT": 5434},
    {"CODE": "EPWA", "ELEVATION_FT": 362},
    {"CODE": "KSFO", "ELEVATION_FT": 13},
    {"CODE": "LSZH", "ELEVATION_FT": 1416},
    {"CODE": "KASE", "ELEVATION_FT": 7820},
    {"CODE": "EPKK", "ELEVATION_FT": 791}
]

df = pd.DataFrame(airports)

df["ELEVATION_M"] = feet_to_metres(df["ELEVATION_FT"])

print(df.round(1))
print(len(df))

is_high = df["ELEVATION_FT"] > 1000
print(is_high)

airports_high = df[is_high].round(1)
print(airports_high)

print(len(airports_high), is_high.sum())
print(len(df))