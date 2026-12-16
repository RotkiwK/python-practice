import pandas as pd

flights = [
    {"REGISTRATION": "SP-ABC", "ALTITUDE_FT": 3500},
    {"REGISTRATION": "SP-DEF", "ALTITUDE_FT": 12000},
    {"REGISTRATION": "SP-GHI", "ALTITUDE_FT": 8000},
    {"REGISTRATION": "SP-JKL", "ALTITUDE_FT": 15000},
]

df = pd.DataFrame(flights)

is_high = df["ALTITUDE_FT"] > 10000
print(is_high)

high_flights = df[is_high]
print(high_flights)

print(len(high_flights))