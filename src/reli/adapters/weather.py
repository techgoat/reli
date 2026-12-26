"""Weather data adapter using Meteostat."""

from datetime import datetime, timedelta
from typing import Optional

from meteostat import Point, Daily

from ..domain.report import ReportSection
from ..utils.security import rate_limit_stub


def fetch_weather_summary(lat: float, lon: float, years: int = 30) -> ReportSection:
    """Fetch a simple 30-year weather summary if coordinates are available."""
    if not rate_limit_stub("meteostat"):
        return ReportSection(
            title="Weather Summary (Last 30 Years)",
            content="Rate limit exceeded (stub).",
            confidence="low",
        )

    end = datetime.now()
    start = end - timedelta(days=years * 365)

    try:
        point = Point(lat, lon)
        data = Daily(point, start, end)
        data = data.fetch()

        if data.empty:
            content = "No historical weather data found for this location."
            sources = ["Meteostat (no data)"]
        else:
            avg_temp = data["tavg"].mean()
            avg_precip = data["prcp"].mean() * 365  # rough annual
            content = (
                f"Approximate averages over available period:\n"
                f"- Mean temperature: {avg_temp:.1f} °C\n"
                f"- Mean annual precipitation: ~{avg_precip:.0f} mm\n\n"
                f"Data points: {len(data)} days. "
                "This is a prototype summary; full decadal analysis is planned."
            )
            sources = ["Meteostat (NOAA-derived historical observations)"]

        return ReportSection(
            title="Weather Summary (Last 30 Years)",
            content=content,
            sources=sources,
            confidence="medium" if not data.empty else "low",
        )
    except Exception as exc:
        return ReportSection(
            title="Weather Summary (Last 30 Years)",
            content=f"Weather data unavailable: {exc}",
            sources=["Meteostat"],
            confidence="low",
        )
