from __future__ import annotations

from datetime import date as Date
from datetime import datetime
from typing import Dict, List, Literal, Optional

from pydantic import BaseModel, Field


class LinkItem(BaseModel):
    name: str
    url: str
    group: Optional[str] = None
    icon: Optional[str] = None


class HealthResponse(BaseModel):
    status: Literal["ok"] = "ok"
    app: str
    time_utc: datetime


class TimePeriod(BaseModel):
    """Simple start/end pair for twilight windows."""

    start: Optional[datetime] = None
    end: Optional[datetime] = None


class AstroQuery(BaseModel):
    lat: float = Field(..., ge=-90, le=90)
    lon: float = Field(..., ge=-180, le=180)
    date: Optional[Date] = None
    tz_override: Optional[str] = Field(
        default=None, description="IANA TZ to force (e.g., Europe/London)."
    )
    elevation_m: float = Field(default=0.0, ge=-430.0, le=9000.0)  # Dead Sea to Everest-ish


class SunTimes(BaseModel):
    timezone: str
    date: Date
    dawn: Optional[datetime] = None
    sunrise: Optional[datetime] = None
    solar_noon: Optional[datetime] = None
    sunset: Optional[datetime] = None
    dusk: Optional[datetime] = None
    day_length_seconds: Optional[int] = None
    is_daylight_now: Optional[bool] = None
    civil_dawn: Optional[datetime] = None
    civil_dusk: Optional[datetime] = None
    nautical_dawn: Optional[datetime] = None
    nautical_dusk: Optional[datetime] = None
    astronomical_dawn: Optional[datetime] = None
    astronomical_dusk: Optional[datetime] = None
    blue_hour_morning: Optional[TimePeriod] = None
    blue_hour_evening: Optional[TimePeriod] = None
    golden_hour_morning: Optional[TimePeriod] = None
    golden_hour_evening: Optional[TimePeriod] = None
    solar_elevation_series: Optional[Dict[str, float]] = None


class MoonInfo(BaseModel):
    phase_day_0_29: int
    phase_name: str
    illumination_fraction_est: float = Field(..., ge=0.0, le=1.0)  # heuristic
    elevation_series: Optional[Dict[str, float]] = None
    next_new_moon: Optional[datetime] = None
    next_full_moon: Optional[datetime] = None
    moonrise: Optional[datetime] = None
    moonset: Optional[datetime] = None


class AstroResponse(BaseModel):
    query: AstroQuery
    timezone: str
    now_local: datetime
    sun: SunTimes
    moon: MoonInfo
    profiling_ms: Optional[Dict[str, float]] = None


class LinksResponse(BaseModel):
    links: List[LinkItem]


class WeatherCondition(BaseModel):
    text: str
    icon: str
    code: int


class WeatherCurrent(BaseModel):
    temp_c: float
    temp_f: float
    feels_like_c: float
    feels_like_f: float
    humidity: int
    wind_kph: float
    wind_mph: float
    wind_dir: str
    pressure_mb: float
    precip_mm: float
    condition: WeatherCondition
    uv: float


class ForecastDay(BaseModel):
    date: str  # YYYY-MM-DD
    date_epoch: int
    max_temp_c: float
    max_temp_f: float
    min_temp_c: float
    min_temp_f: float
    avg_temp_c: float
    avg_temp_f: float
    max_wind_kph: float
    max_wind_mph: float
    total_precip_mm: float
    avg_humidity: int
    condition: WeatherCondition
    uv: float
    daily_chance_of_rain: int
    daily_chance_of_snow: int


class WeatherForecast(BaseModel):
    days: List[ForecastDay]


class WeatherResponse(BaseModel):
    location: str
    region: Optional[str] = None
    country: str
    localtime: str
    current: WeatherCurrent
    forecast: Optional[WeatherForecast] = None
