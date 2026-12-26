"""Orchestrates adapters into a complete LocationReport."""

from datetime import datetime, timezone
from typing import Optional

from ..adapters.case_law import fetch_property_rights_case_law
from ..adapters.weather import fetch_weather_summary
from ..domain.location import Location
from ..domain.report import LocationReport, ReportSection
from ..utils.logging import JSONLogger
from ..utils.security import sanitize_location_query


def generate_report(raw_query: str, lat: Optional[float] = None, lon: Optional[float] = None) -> LocationReport:
    """Build a prototype report from available adapters."""
    query = sanitize_location_query(raw_query)
    location = Location(query=query)

    # Very simple parsing for demo purposes
    parts = [p.strip() for p in query.split(",")]
    if len(parts) >= 2:
        location.city = parts[0]
        location.state = parts[1]
    else:
        location.address = query

    logger = JSONLogger()
    logger.log("report_start", {"query": query, "location": location.display_name()})

    report = LocationReport(
        location=location.display_name(),
        generated_at=datetime.now(timezone.utc),
    )

    # Weather (only if coordinates provided; otherwise stub note)
    if lat is not None and lon is not None:
        weather = fetch_weather_summary(lat, lon)
    else:
        weather = ReportSection(
            title="Weather Summary (Last 30 Years)",
            content=(
                "Coordinates not supplied in this prototype run. "
                "Provide lat/lon or integrate geocoding (Nominatim) for automatic weather fetch. "
                "Meteostat adapter is ready."
            ),
            sources=["Meteostat (adapter ready)"],
            confidence="low",
        )
    report.add_section("weather", weather)

    # Property rights case law
    case_law = fetch_property_rights_case_law(location.state, location.city)
    report.add_section("case_law", case_law)

    # Placeholder sections for remaining domains
    placeholders = [
        ("history", "Location History", "Historical context, founding, major events (Wikipedia / local archives — planned)."),
        ("taxation", "Taxation History", "Assessment trends, tax rates, and delinquency data (county assessor — planned)."),
        ("political", "Historical Political Climate", "Voting patterns, local governance, and policy environment (election data — planned)."),
        ("rights", "Water & Mineral Rights", "Whether water and mineral rights are typically included or severed in this jurisdiction (state statutes + title research — planned)."),
        ("industrial", "Nearby Industrial Impacts", "Superfund sites, TRI releases, nuclear facilities, toxic dumping (EPA data — planned)."),
        ("crime", "Crime Summary", "Violent and property crime trends (FBI CDE / local PD — planned)."),
        ("events", "Address-Specific Events", "Notable incidents or 'horrific consequences' associated with the specific address (news search — planned; handle sensitively)."),
    ]

    for key, title, content in placeholders:
        report.add_section(
            key,
            ReportSection(title=title, content=content, confidence="low"),
        )

    report.notes.append("This is a prototype skeleton. Most sections are stubs pending adapter implementation.")
    report.notes.append("Always verify legal, environmental, and financial information with qualified professionals.")

    logger.log("report_complete", {"sections": list(report.sections.keys()), "sources": len(report.overall_sources)})

    return report
