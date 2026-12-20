# Project Documentation: F1 Tyre Strategy Analysis (Monza 2024)

**Author:** Mohammed Irfaan Ally Bundhee
**Tools:** Python, pandas, matplotlib, requests, OpenF1 API

---

## 1. Overview

This project uses real Formula 1 lap data to answer one strategy question from the 2024 Italian Grand Prix at Monza:

> Charles Leclerc won the race with a **1-stop** strategy, while Lewis Hamilton stopped **twice**. Was Hamilton's second pit stop worth it?

**Short answer:** No. Hamilton's fresher tyres made him faster at the end, but not fast enough to win back the time he lost in the pit lane. The second stop cost him about **10 seconds** overall.

## 2. Objectives

- Collect lap-by-lap race data from a public API
- Clean the data so lap times reflect tyre performance only
- Link every lap to the tyre compound used
- Measure how much time fresh tyres gained on track
- Measure how much time a pit stop really costs
- Compare the two and give a clear verdict

## 3. Data Source

| Item | Detail |
|---|---|
| Source | OpenF1 API (https://openf1.org), free historical F1 data |
| Session | 2024 Italian Grand Prix, Race (`session_key = 9590`) |
| `laps` endpoint | Lap number, lap time and pit-out flag for every driver |
| `stints` endpoint | Tyre compound and the first/last lap of each stint |
| Drivers analysed | Leclerc (#16), Hamilton (#44) |

**Note:** I first used the FastF1 library, but that data now requires a paid F1TV account, so I switched to the free OpenF1 API.

## 4. Method

### 4.1 Data collection
The script calls the OpenF1 API with `requests` and loads the `laps` and `stints` results into two pandas DataFrames.

### 4.2 Data cleaning
Some laps are slow for reasons that have nothing to do with tyres. These were removed:

| Removed | Why |
|---|---|
| Lap 1 | Standing start, always slow |
| Pit out-laps | Car is leaving the pit lane |
| Pit in-laps | Car is slowing down to enter the pits (last lap of each stint, except the final stint) |
| Missing lap times | No data to use |

About 5% of laps were removed.

### 4.3 Merging laps with tyre stints
Each lap was joined to the driver's stints, then filtered so a lap only matches the stint where `lap_start <= lap_number <= lap_end`. This gives the tyre compound for every lap.

### 4.4 Analysis
1. **Pace on fresh vs old tyres:** average lap time of both drivers over the final 15 laps (laps 39 to 53), when Hamilton had fresh Hards and Leclerc had old Hards.
2. **Time gained on track:** difference per lap x 15 laps.
3. **Real cost of a pit stop:**
   `pit loss = (in-lap + out-lap) - 2 x driver's median clean lap`
4. **Net result:** time gained on track minus the cost of the second stop.

### 4.5 Visualisation
Two scatter charts made with matplotlib:
- `leclerc_monza_2024.png`: Leclerc's lap times coloured by tyre compound
- `leclerc_vs_hamilton.png`: Leclerc (1 stop) vs Hamilton (2 stops)

## 5. Results

| Metric | Value |
|---|---|
| Leclerc average lap, laps 39-53 (old Hards) | 83.601 s |
| Hamilton average lap, laps 39-53 (fresh Hards) | 82.690 s |
| Hamilton faster per lap | 0.911 s |
| Time gained on track (15 laps) | 13.7 s |
| Cost of Hamilton's 2nd pit stop | 23.5 s |
| **Net result of the 2nd stop** | **-9.8 s** |

### Key findings
- Leclerc's Medium tyres wore out fast (lap times rose from around lap 10), so he pitted on lap 15.
- His Hard tyres then held their pace for 37 laps, so a second stop was never needed.
- Hamilton's fresh tyres were almost a second per lap faster at the end, but a pit stop at Monza costs over 20 seconds, so he could not win that time back in 15 laps.

## 6. Conclusion

At Monza, where the pit lane is long and the Hard tyre lasted, the **1-stop strategy was the better choice**. Hamilton's second stop lost him roughly 10 seconds. It's like football: changing tactics late only pays off if the time you lose making the change is smaller than what you gain afterwards.

## 7. Limitations

- Only one race and two drivers were analysed.
- Lap times mix tyre wear (slower) with fuel burn (faster). This analysis does not separate the two.
- Traffic and dirty air affected some laps (for example Hamilton's laps 17 to 22).

## 8. Future Improvements

- Correct lap times for fuel burn to isolate tyre wear
- Extend the analysis to all drivers and several races
- Build a simple model to predict the best lap to pit

## 9. How to Run

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
python load_race.py
```

The script prints the results to the console and saves the two charts as PNG files.

## 10. Project Files

| File | Purpose |
|---|---|
| `load_race.py` | Downloads, cleans, analyses and plots the data |
| `requirements.txt` | Python libraries needed |
| `leclerc_monza_2024.png` | Chart 1 |
| `leclerc_vs_hamilton.png` | Chart 2 |
| `README.md` | Short project summary |
| `docs/PROJECT_DOCUMENTATION.md` | This document |
