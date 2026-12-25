"""Data loading, regional filtering, chronological splits, and declustering."""

from __future__ import annotations

import hashlib
import os
import urllib.request

import numpy as np
import pandas as pd

SEED = 42
R_EARTH_KM = 6371.0
KEEP = ["time", "latitude", "longitude", "depth", "mag", "magType", "place"]
NEIGHBOR_COUNTRIES = [
    "Philippines", "Timor Leste", "Papua New Guinea", "Palau", "Malaysia",
    "Australia", "Singapore", "Thailand", "India", "Myanmar", "Brunei",
    "Philippine Islands region", "East Timor region", "Timor region", "Palau region",
]
USGS_BASE = (
    "https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv"
    "&minmagnitude=4&minlatitude=-11&maxlatitude=6&minlongitude=95&maxlongitude=141"
)


def load_clean_csv(path: str = "data/processed/gempa_indonesia_bersih.csv") -> pd.DataFrame:
    df = pd.read_csv(path)[KEEP].copy()
    df["time"] = pd.to_datetime(df["time"], utc=True, format="ISO8601")
    df = df.sort_values("time").reset_index(drop=True)
    return df


def download_usgs_raw(path: str = "usgs_raw.csv", start_year: int = 2010, end_year: int = 2025) -> pd.DataFrame:
    if os.path.exists(path):
        return pd.read_csv(path)
    parts = []
    for year in range(start_year, end_year + 1):
        url = f"{USGS_BASE}&starttime={year}-01-01&endtime={year + 1}-01-01"
        parts.append(pd.read_csv(url))
    raw = pd.concat(parts, ignore_index=True).drop_duplicates("id").reset_index(drop=True)
    raw.to_csv(path, index=False)
    return raw


def clean_usgs_region(raw: pd.DataFrame) -> pd.DataFrame:
    df = raw[raw["type"] == "earthquake"].copy()
    suffix = df["place"].fillna("").str.split(",").str[-1].str.strip()
    df = df[~suffix.isin(NEIGHBOR_COUNTRIES)][KEEP].copy()
    try:
        df["time"] = pd.to_datetime(df["time"], utc=True, format="ISO8601")
    except (ValueError, TypeError):
        df["time"] = pd.to_datetime(df["time"], utc=True)
    return df.sort_values("time").reset_index(drop=True)


def add_calendar_columns(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["year"] = out["time"].dt.year
    out["month"] = out["time"].dt.month
    out["hour"] = out["time"].dt.hour
    return out


def chronological_split(df: pd.DataFrame, cutoff_year: int = 2017) -> tuple[pd.DataFrame, pd.DataFrame]:
    dated = add_calendar_columns(df)
    train = dated[dated.year <= cutoff_year].reset_index(drop=True)
    test = dated[dated.year > cutoff_year].reset_index(drop=True)
    return train, test


def period(df: pd.DataFrame, start: int, end: int) -> pd.DataFrame:
    dated = add_calendar_columns(df)
    return dated[dated.year.between(start, end)].reset_index(drop=True)


def decluster_gardner_knopoff(df: pd.DataFrame) -> pd.DataFrame:
    d = df.reset_index(drop=True)
    t = (d.time - d.time.iloc[0]).dt.total_seconds().values / 86400
    la, lo, m = np.radians(d.latitude.values), np.radians(d.longitude.values), d.mag.values
    keep = np.ones(len(d), bool)
    for i in np.argsort(-m, kind="stable"):
        if not keep[i]:
            continue
        radius = 10 ** (0.1238 * m[i] + 0.983)
        window = 10 ** (0.032 * m[i] + 2.7389) if m[i] >= 6.5 else 10 ** (0.5409 * m[i] - 0.547)
        j = np.arange(np.searchsorted(t, t[i], "right"), np.searchsorted(t, t[i] + window, "right"))
        h = np.sin((la[j] - la[i]) / 2) ** 2 + np.cos(la[i]) * np.cos(la[j]) * np.sin((lo[j] - lo[i]) / 2) ** 2
        keep[j[(2 * R_EARTH_KM * np.arcsin(np.sqrt(h)) <= radius) & (m[j] <= m[i])]] = False
    return d[keep].reset_index(drop=True)


def sha256_file(path: str) -> str:
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()
