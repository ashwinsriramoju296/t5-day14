"""Track 5 Day 14 observation logic: read cached JSON, compute readings and alerts."""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def load_json(name):
    with open(DATA / name, "r", encoding="utf-8") as f:
        return json.load(f)


# --- Proof 1: Germany wind (Open-Meteo forecast) ---
def germany_series():
    d = load_json("openmeteo_germany_wind.json")
    h = d["hourly"]
    rows = []
    for i, t in enumerate(h["time"]):
        rows.append({
            "time": t,
            "wind_kmh": h["wind_speed_10m"][i],
            "gust_kmh": h["wind_gusts_10m"][i],
            "temp_c": h["temperature_2m"][i],
        })
    return rows


def germany_peak():
    rows = germany_series()
    return max(rows, key=lambda r: r["wind_kmh"])


def germany_alert(threshold=50.0):
    return germany_peak()["wind_kmh"] >= threshold


# --- Proof 2: France space weather (NOAA SWPC planetary Kp) ---
def france_kp_series():
    d = load_json("noaa_swpc_kp.json")
    rows = []
    for e in d:
        rows.append({"time": e["time_tag"], "kp": e["Kp"]})
    return rows


def france_latest_kp():
    rows = france_kp_series()
    return max(rows, key=lambda r: r["time"])


def france_alert(threshold=5.0):
    return france_latest_kp()["kp"] >= threshold


# --- Proof 3: Italy sea surface temperature (Open-Meteo Marine) ---
def italy_series():
    d = load_json("openmeteo_italy_marine.json")
    h = d["hourly"]
    rows = []
    for i, t in enumerate(h["time"]):
        rows.append({
            "time": t,
            "sst_c": h["sea_surface_temperature"][i],
            "wave_m": h["wave_height"][i],
            "period_s": h["wave_period"][i],
        })
    return rows


def italy_peak_sst():
    rows = italy_series()
    return max(rows, key=lambda r: r["sst_c"])


def italy_alert(threshold=28.0):
    return italy_peak_sst()["sst_c"] >= threshold
