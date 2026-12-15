"""
F1 Tyre Strategy Analysis - Monza 2024 (Italian Grand Prix)

Question: Leclerc won with a 1-stop strategy while Hamilton stopped twice.
Was the second pit stop worth it?

Data source: OpenF1 API (https://openf1.org), free historical F1 data.
"""

import requests
import pandas as pd
import matplotlib.pyplot as plt

SESSION_KEY = 9590          # Monza 2024, Race
BASE_URL = "https://api.openf1.org/v1"


# ---------------------------------------------------------------
# 1. Download the data
# ---------------------------------------------------------------

# Every lap of every driver
laps = pd.DataFrame(requests.get(f"{BASE_URL}/laps?session_key={SESSION_KEY}").json())
laps = laps[["driver_number", "lap_number", "lap_duration", "is_pit_out_lap"]]

# Every tyre stint (which compound, from which lap to which lap)
stints = pd.DataFrame(requests.get(f"{BASE_URL}/stints?session_key={SESSION_KEY}").json())
stints = stints[["driver_number", "stint_number", "compound", "lap_start", "lap_end"]]


# ---------------------------------------------------------------
# 2. Clean the laps
#    Remove laps that are slow for reasons other than tyre wear
# ---------------------------------------------------------------

# Remove pit out-laps, lap 1 (standing start) and missing times
clean = laps[
    (laps["is_pit_out_lap"] == False)
    & (laps["lap_number"] > 1)
    & (laps["lap_duration"].notna())
]


# ---------------------------------------------------------------
# 3. Add the tyre compound to every lap
# ---------------------------------------------------------------

# Join on driver, then keep only the stint each lap belongs to
merged = clean.merge(stints, on="driver_number")
merged = merged[
    (merged["lap_number"] >= merged["lap_start"])
    & (merged["lap_number"] <= merged["lap_end"])
]

# Remove in-laps: the last lap of every stint, except the final stint (that one ends at the flag)
merged["final_lap"] = merged.groupby("driver_number")["lap_end"].transform("max")
merged["is_in_lap"] = (merged["lap_number"] == merged["lap_end"]) & (merged["lap_end"] < merged["final_lap"])
merged = merged[merged["is_in_lap"] == False]


# ---------------------------------------------------------------
# 4. Charts
# ---------------------------------------------------------------

# Chart 1: Leclerc's lap times, coloured by tyre compound
plt.figure()
lec = merged[merged["driver_number"] == 16]

for compound in lec["compound"].unique():
    data = lec[lec["compound"] == compound]
    plt.scatter(data["lap_number"], data["lap_duration"], label=compound)

plt.xlabel("Lap")
plt.ylabel("Lap time (seconds)")
plt.title("Leclerc - Monza 2024")
plt.legend()
plt.savefig("leclerc_monza_2024.png", dpi=150)

# Chart 2: Leclerc (1 stop) vs Hamilton (2 stops)
plt.figure()
drivers = {16: "Leclerc (1 stop)", 44: "Hamilton (2 stops)"}

for number, name in drivers.items():
    data = merged[merged["driver_number"] == number]
    plt.scatter(data["lap_number"], data["lap_duration"], label=name)

plt.xlabel("Lap")
plt.ylabel("Lap time (seconds)")
plt.title("1-stop vs 2-stop - Monza 2024")
plt.legend()
plt.savefig("leclerc_vs_hamilton.png", dpi=150)


# ---------------------------------------------------------------
# 5. How much did Hamilton gain with fresher tyres? (laps 39-53)
# ---------------------------------------------------------------

late = merged[(merged["lap_number"] >= 39) & (merged["driver_number"].isin([16, 44]))]
avg = late.groupby("driver_number")["lap_duration"].mean()

gap = avg[16] - avg[44]
gained = gap * 15

print("Average lap, laps 39-53:")
print("  Leclerc :", round(avg[16], 3), "s")
print("  Hamilton:", round(avg[44], 3), "s")
print("Hamilton faster per lap by:", round(gap, 3), "s")
print("Total gained over 15 laps:", round(gained, 1), "s")


# ---------------------------------------------------------------
# 6. How much did each pit stop really cost?
#    pit loss = (in-lap + out-lap) - 2 x a normal lap
# ---------------------------------------------------------------

def lap_time(driver, lap):
    """Return one driver's time on one lap (from the uncleaned table)."""
    row = laps[(laps["driver_number"] == driver) & (laps["lap_number"] == lap)]
    return row["lap_duration"].iloc[0]


def pit_loss(driver, in_lap):
    """Return the seconds lost by a pit stop, using the driver's median clean lap as 'normal'."""
    normal = merged[merged["driver_number"] == driver]["lap_duration"].median()
    return lap_time(driver, in_lap) + lap_time(driver, in_lap + 1) - 2 * normal


print()
print("Pit stop cost:")
print("  Leclerc  stop   (lap 15):", round(pit_loss(16, 15), 1), "s")
print("  Hamilton stop 1 (lap 15):", round(pit_loss(44, 15), 1), "s")
print("  Hamilton stop 2 (lap 37):", round(pit_loss(44, 37), 1), "s")


# ---------------------------------------------------------------
# 7. Verdict
# ---------------------------------------------------------------

net = gained - pit_loss(44, 37)

print()
print("Hamilton's 2nd stop: gained", round(gained, 1), "s on track, lost",
      round(pit_loss(44, 37), 1), "s in the pits")
print("Net result:", round(net, 1), "s")

if net < 0:
    print("Verdict: the 2nd stop was NOT worth it. The 1-stop was faster.")
else:
    print("Verdict: the 2nd stop paid off.")
