"""Feature representations: standardized set C, 3D hypocenter, and engineered features."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator, TransformerMixin
from sklearn.preprocessing import StandardScaler

R_EARTH_KM = 6371.0


def set_c_raw(df: pd.DataFrame) -> np.ndarray:
    return np.c_[df.latitude, df.longitude, np.log1p(df.depth)]


class SetC(BaseEstimator, TransformerMixin):
    def __init__(self):
        self.scaler_ = None

    def fit(self, X, y=None):
        self.scaler_ = StandardScaler().fit(set_c_raw(X))
        return self

    def transform(self, X):
        return self.scaler_.transform(set_c_raw(X))


class Hiposenter3D(BaseEstimator, TransformerMixin):
    def __init__(self, alpha: float = 1.0, radius_km: float = R_EARTH_KM):
        self.alpha = alpha
        self.radius_km = radius_km

    def fit(self, X, y=None):
        return self

    def transform(self, X):
        return xyz(X, alpha=self.alpha, radius_km=self.radius_km)


def xyz(df: pd.DataFrame, alpha: float = 1.0, radius_km: float = R_EARTH_KM) -> np.ndarray:
    lat = np.radians(df.latitude.to_numpy())
    lon = np.radians(df.longitude.to_numpy())
    r = radius_km - alpha * df.depth.to_numpy()
    return np.c_[r * np.cos(lat) * np.cos(lon), r * np.cos(lat) * np.sin(lon), r * np.sin(lat)]


def haversine_radians(df: pd.DataFrame) -> np.ndarray:
    return np.radians(df[["latitude", "longitude"]].to_numpy())


def cell_key(df: pd.DataFrame) -> pd.Series:
    return (
        np.floor(df.latitude).astype(int).astype(str)
        + "_"
        + np.floor(df.longitude).astype(int).astype(str)
    )


class FeatureEngineer(BaseEstimator, TransformerMixin):
    def __init__(self, alpha: float = 1.0):
        self.alpha = alpha

    def fit(self, X, y=None):
        self.cell_counts_ = cell_key(X).value_counts()
        self.median_dt_hours_ = (
            X.time.diff().dt.total_seconds() / 3600
        ).median()
        return self

    def transform(self, X) -> pd.DataFrame:
        la, lo = np.radians(X.latitude), np.radians(X.longitude)
        rad = R_EARTH_KM - self.alpha * X.depth.to_numpy()
        dt = (X.time.diff().dt.total_seconds() / 3600).fillna(self.median_dt_hours_)
        month = X.time.dt.month
        hour = X.time.dt.hour
        return pd.DataFrame(
            dict(
                x_km=rad * np.cos(la) * np.cos(lo),
                y_km=rad * np.cos(la) * np.sin(lo),
                z_km=rad * np.sin(la),
                log_depth=np.log1p(X.depth),
                mag=X.mag.to_numpy(),
                month_sin=np.sin(2 * np.pi * month / 12),
                month_cos=np.cos(2 * np.pi * month / 12),
                hour_sin=np.sin(2 * np.pi * hour / 24),
                hour_cos=np.cos(2 * np.pi * hour / 24),
                log_dt=np.log1p(dt),
                log_density=np.log1p(cell_key(X).map(self.cell_counts_).fillna(0)),
            ),
            index=X.index,
        )


def baseline_10_features(df: pd.DataFrame, cell_counts: pd.Series, median_dt_hours: float) -> np.ndarray:
    dt = (df.time.diff().dt.total_seconds() / 3600).fillna(median_dt_hours)
    mo = 2 * np.pi * df.time.dt.month / 12
    hr = 2 * np.pi * df.time.dt.hour / 24
    return np.c_[
        df.latitude,
        df.longitude,
        np.log1p(df.depth),
        df.mag,
        np.sin(mo),
        np.cos(mo),
        np.sin(hr),
        np.cos(hr),
        np.log1p(dt),
        np.log1p(cell_key(df).map(cell_counts).fillna(0)),
    ]
