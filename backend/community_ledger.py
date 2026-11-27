"""
Vāyu Yantra (वायु यंत्र) - Community Collective Action & Clean Air Ledger
Tracks neighborhood initiatives, collective emissions prevented,
localized open-burning incident reports, and community clean-air corridors.
"""

from typing import Dict, List, Any
import datetime

class CommunityLedger:
    """Manages community clean-air pledges, reports, and collective impact metrics."""

    def __init__(self):
        # Seeded realistic community collective actions (e.g. RWA, apartment clusters, neighborhoods)
        self.pledges: List[Dict[str, Any]] = [
            {
                "id": "pledge-1",
                "community": "Mayur Vihar Phase 1 RWA",
                "initiative": "Electric Radiant Heaters for Night Security Guards",
                "description": "Replaced 6 open wood/scrap fires with 1500W infrared heaters at building gates.",
                "participants": 420,
                "pm25_avoided_kg": 38.4,
                "co2_saved_kg": 1280.0,
                "status": "Active & Verified"
            },
            {
                "id": "pledge-2",
                "community": "DLF Phase 5 Green Corridor Group",
                "initiative": "Metro Feeder Electric Shuttle & Carpool Pods",
                "description": "Organized 14 shared EV pools to Sector 54 Metro station, avoiding 84 solo car trips daily.",
                "participants": 168,
                "pm25_avoided_kg": 12.6,
                "co2_saved_kg": 2450.0,
                "status": "Active & Verified"
            },
            {
                "id": "pledge-3",
                "community": "Indirapuram Clean Air Collective",
                "initiative": "DIY Corsi-Rosenthal Community Workshop",
                "description": "Bulk-purchased MERV-13 filters and built 85 CR boxes for primary classrooms and senior rooms.",
                "participants": 290,
                "pm25_avoided_kg": 45.2,
                "co2_saved_kg": 850.0,
                "status": "Active & Verified"
            },
            {
                "id": "pledge-4",
                "community": "Model Town Residents Welfare Society",
                "initiative": "Construction Dust Sprinkling & Anti-Smog Gun Mandate",
                "description": "Enforced wet-sprinkling on 4 local renovation sites and installed green geotextile barriers.",
                "participants": 115,
                "pm25_avoided_kg": 72.0,
                "co2_saved_kg": 420.0,
                "status": "Active & Verified"
            }
        ]

        # Municipal grievance report drafts
        self.reports: List[Dict[str, Any]] = [
            {
                "id": "rep-101",
                "timestamp": "2026-11-27 18:30",
                "location": "Near Anand Vihar ISBT Flyover",
                "incident_type": "Open Biomass & Leaf Burning",
                "severity": "Critical",
                "ai_drafted_notice": "Urgent Violation Report: Uncontrolled open biomass combustion detected at Anand Vihar Flyover perimeter violating GRAP IV orders. Immediate municipal enforcement and water mist suppression requested.",
                "status": "Escalated to Green Delhi App / CPCB Portal"
            }
        ]

    def get_summary_metrics(self) -> Dict[str, Any]:
        """Calculates cumulative community-wide clean air contribution."""
        total_participants = sum(p["participants"] for p in self.pledges)
        total_pm25_kg = sum(p["pm25_avoided_kg"] for p in self.pledges)
        total_co2_kg = sum(p["co2_saved_kg"] for p in self.pledges)

        return {
            "total_active_communities": len(self.pledges),
            "total_participating_families": total_participants,
            "total_pm25_avoided_kg": round(total_pm25_kg, 1),
            "total_co2_saved_tons": round(total_co2_kg / 1000.0, 2),
            "total_clean_air_hours_generated": total_participants * 18,
            "equivalent_trees_planted": round(total_co2_kg / 21.0),
            "pledges": self.pledges,
            "recent_reports": self.reports
        }

    def add_pledge(self, community: str, initiative: str, description: str, participants: int, pm25_kg: float, co2_kg: float) -> Dict[str, Any]:
        new_p = {
            "id": f"pledge-{len(self.pledges) + 1}",
            "community": community,
            "initiative": initiative,
            "description": description,
            "participants": participants,
            "pm25_avoided_kg": pm25_kg,
            "co2_saved_kg": co2_kg,
            "status": "Active & Verified"
        }
        self.pledges.insert(0, new_p)
        return new_p

    def draft_municipal_report(self, location: str, incident_type: str, details: str) -> Dict[str, Any]:
        ai_notice = (
            f"URGENT VIOLATION NOTICE: Under Section 19(5) of the Air (Prevention and Control of Pollution) Act "
            f"and active GRAP mandates, illegal {incident_type} reported at '{location}'. "
            f"Details: {details}. Localized ground-level PM2.5 spike hazardous to nearby residents. "
            f"Requesting immediate dispatch of flying squad and water misting."
        )
        report = {
            "id": f"rep-{len(self.reports) + 101}",
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "location": location,
            "incident_type": incident_type,
            "severity": "High",
            "ai_drafted_notice": ai_notice,
            "status": "Ready to Submit to Municipal Portal"
        }
        self.reports.insert(0, report)
        return report
