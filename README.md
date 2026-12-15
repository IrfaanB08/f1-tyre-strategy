# 🏎️ F1 Tyre Strategy Analysis: Monza 2024

**Question:** At the 2024 Italian Grand Prix, Charles Leclerc won with a **1-stop** strategy while Lewis Hamilton stopped **twice**. Was Hamilton's second pit stop worth it?

**Answer:** No. Fresher tyres made Hamilton **0.91s per lap faster** at the end of the race, gaining **13.7s** over 15 laps, but the extra stop cost **23.5s** in the pits. Net result: **about 10 seconds lost**.

---

## 📊 Key charts

### Leclerc's race: lap time by tyre compound
![Leclerc lap times](leclerc_monza_2024.png)

The Medium tyre wore out quickly (lap times rose from lap 10), so Leclerc pitted on lap 15. The Hard tyre held its pace for 37 laps, which made a second stop unnecessary.

### 1-stop vs 2-stop: Leclerc vs Hamilton
![Leclerc vs Hamilton](leclerc_vs_hamilton.png)

---

## 🔢 Results

| Metric | Value |
|---|---|
| Leclerc average lap, laps 39–53 (old Hards) | 83.601s |
| Hamilton average lap, laps 39–53 (fresh Hards) | 82.690s |
| Hamilton faster per lap | 0.911s |
| Time gained on track (15 laps) | 13.7s |
| Cost of Hamilton's 2nd pit stop | 23.5s |
| **Net result of the 2nd stop** | **−9.8s** |

---

## 🛠️ Method

1. **Data collection:** pulled lap times and tyre stints from the [OpenF1 API](https://openf1.org) with `requests`
2. **Cleaning:** removed lap 1 (standing start), pit out-laps, pit in-laps and missing times, so the remaining laps reflect tyre performance (about 5% of laps removed)
3. **Merging:** joined each lap to its tyre stint to know the compound used on every lap
4. **Analysis:** compared average pace in the final 15 laps, and measured the real cost of each pit stop as *(in-lap + out-lap) − 2 × median lap*
5. **Visualisation:** scatter plots with `matplotlib`

**Data note:** I first used the FastF1 library, but since October 2026 Formula 1 requires a paid F1TV account for that data. I switched to the free OpenF1 API instead.

---

## ⚠️ Limitations

- One race and two drivers only
- Lap times mix **tyre wear** (slower) with **fuel burn** (faster), and this analysis doesn't separate the two
- Traffic and dirty air affect some laps (e.g. Hamilton's laps 17–22)

---

## ▶️ How to run

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python load_race.py
```

## 🧰 Tech stack
Python · pandas · matplotlib · requests · OpenF1 REST API
