"""Adapter for municipal and state property rights case law that may affect owner interests.

Prototype stub. Future implementation will query CourtListener, state reporter APIs,
or curated datasets of water rights, mineral rights, takings, and related cases.
"""

from ..domain.report import ReportSection


def fetch_property_rights_case_law(state: str | None, city: str | None) -> ReportSection:
    """Return a structured section on relevant property rights case law."""
    location_note = ""
    if state:
        location_note = f" for {state}"
        if city:
            location_note += f" / {city}"

    content = (
        f"**Prototype section** — Municipal and state property rights case law{location_note}.\n\n"
        "This data source is intended to surface cases that may impinge on property-owner interests, including:\n"
        "- Water rights (riparian, prior appropriation, groundwater correlative rights)\n"
        "- Mineral rights severance and surface-use conflicts\n"
        "- Takings / inverse condemnation related to regulation or public works\n"
        "- Public trust doctrine applications\n"
        "- Zoning and land-use restrictions with constitutional implications\n\n"
        "**Planned sources:**\n"
        "- CourtListener API (federal + state opinions)\n"
        "- State supreme court and appellate reporter feeds\n"
        "- Secondary sources (e.g., Practical Law water rights notes, state AG opinions)\n\n"
        "Example themes often relevant:\n"
        "- Navigable waters and equal-footing doctrine\n"
        "- Groundwater as real property vs. personal property once severed\n"
        "- Priority of appropriative rights and reasonable-use limits\n\n"
        "Full retrieval and summarization is a near-term roadmap item."
    )

    return ReportSection(
        title="Property Rights Case Law (Municipal & State)",
        content=content,
        sources=[
            "CourtListener (planned)",
            "State court reporters (planned)",
            "Practical Law / secondary legal research (planned)",
        ],
        confidence="low",
    )
