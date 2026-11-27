"""
Vāyu Yantra (वायु यंत्र) - FastAPI Web & API Application Server
Serves scientific APIs, GenAI Copilot endpoints, and the responsive glassmorphic UI.
"""

import os
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional

from backend.vayu_engine import VayuEngine, CITY_PROFILES, EMISSION_FACTORS, VENTILATION_RATES
from backend.genai_assistant import GenAIAssistant
from backend.community_ledger import CommunityLedger

app = FastAPI(
    title="Vāyu Yantra (वायु यंत्र) API",
    description="GenAI Urban Winter Smog Navigation & Direct Impact Suite",
    version="2.0.0"
)

# Instantiate engines
genai = GenAIAssistant()
ledger = CommunityLedger()

# Serve static files
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
static_dir = os.path.join(parent_dir, "static")

if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

# Request Models
class ChatRequest(BaseModel):
    message: str
    city_key: str = "delhi_anand_vihar"
    vulnerable_members: List[str] = ["Children", "Elderly"]
    housing_type: str = "Apartment (Middle Floor)"

class RoutineItem(BaseModel):
    hour: int = 7
    activity: str = "Morning Walk / Jog"
    duration_minutes: int = 45
    is_outdoor: bool = True
    commute_km: float = 0.0
    commute_mode: str = "none"

class OptimizeRoutineRequest(BaseModel):
    city_key: str = "delhi_anand_vihar"
    routine: List[RoutineItem]

class RoomAuditRequest(BaseModel):
    room_name: str = "Master Bedroom"
    length_ft: float = 14.0
    width_ft: float = 12.0
    has_ac: bool = True
    window_count: int = 2
    cooking_source: str = "lpg_gas"
    carpet_present: bool = False
    plants_present: int = 1

class ImpactSimulationRequest(BaseModel):
    city_key: str = "delhi_anand_vihar"
    daily_commute_km: float = 18.0
    commute_mode_current: str = "diesel_car_solo"
    commute_mode_alternative: str = "electric_metro"
    morning_outdoor_mins: int = 40
    outdoor_mask: str = "n95_ffp2"
    home_purifier: str = "diy_corsi_rosenthal"
    heating_source: str = "electric_radiant"  # vs wood_fire

class CommunityPledgeRequest(BaseModel):
    community: str
    initiative: str
    description: str
    participants: int
    pm25_avoided_kg: float
    co2_saved_kg: float

class ViolationReportRequest(BaseModel):
    location: str
    incident_type: str
    details: str

# API Routes
@app.get("/")
def serve_index():
    index_path = os.path.join(static_dir, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "Vāyu Yantra API active. Static dashboard loading..."}

@app.get("/api/cities")
def get_cities():
    """Returns available megacity profiles."""
    return {"cities": CITY_PROFILES}

@app.get("/api/diurnal-curve")
def get_diurnal_curve(city_key: str = "delhi_anand_vihar"):
    """Returns 24-hour diurnal inversion, PM2.5, AQI, and safe windows."""
    curve = VayuEngine.calculate_diurnal_curve(city_key)
    city = CITY_PROFILES.get(city_key, CITY_PROFILES["delhi_anand_vihar"])
    return {
        "city": city,
        "hourly_data": curve,
        "optimal_window": "13:00 - 16:30 (Boundary layer mixing peak)",
        "hazard_window": "06:00 - 09:30 & 18:30 - 21:30 (Inversion trap)"
    }

@app.post("/api/chat")
def chat_with_copilot(req: ChatRequest):
    """GenAI conversational co-pilot response."""
    context = {
        "city_key": req.city_key,
        "vulnerable_members": req.vulnerable_members,
        "housing_type": req.housing_type
    }
    return genai.chat_copilot(req.message, context)

@app.post("/api/optimize-routine")
def optimize_routine(req: OptimizeRoutineRequest):
    """Dynamic routine synthesizer with dose & emission calculations."""
    routine_dicts = [item.dict() for item in req.routine]
    return genai.optimize_daily_routine(routine_dicts, req.city_key)

@app.post("/api/iaq-audit")
def iaq_audit(req: RoomAuditRequest):
    """Multimodal room audit with DIY Corsi-Rosenthal blueprints."""
    return genai.multimodal_room_audit(
        room_name=req.room_name,
        length_ft=req.length_ft,
        width_ft=req.width_ft,
        has_ac=req.has_ac,
        window_count=req.window_count,
        cooking_source=req.cooking_source,
        carpet_present=req.carpet_present,
        plants_present=req.plants_present
    )

@app.post("/api/simulate-impact")
def simulate_impact(req: ImpactSimulationRequest):
    """Interactive What-If impact simulation."""
    city = CITY_PROFILES.get(req.city_key, CITY_PROFILES["delhi_anand_vihar"])
    base_pm25 = city["base_pm25"]

    # 1. Commute emissions & dose
    commute_stats = VayuEngine.calculate_commute_comparison(
        req.daily_commute_km,
        req.commute_mode_current,
        req.commute_mode_alternative
    )

    # 2. Outdoor exposure dose
    # Baseline: outdoors with no mask
    base_outdoor_dose = VayuEngine.compute_inhaled_dose(
        pm25_concentration=base_pm25 * 1.25, # morning peak
        duration_minutes=req.morning_outdoor_mins,
        activity="exercise_jogging",
        mask_protection="none",
        indoor=False
    )
    # Optimized: outdoors with chosen mask or indoor shift
    opt_outdoor_dose = VayuEngine.compute_inhaled_dose(
        pm25_concentration=base_pm25 * 0.75, # afternoon window
        duration_minutes=req.morning_outdoor_mins,
        activity="exercise_jogging",
        mask_protection=req.outdoor_mask,
        indoor=False
    )
    outdoor_dose_saved = max(0.0, base_outdoor_dose - opt_outdoor_dose)

    # 3. Indoor exposure dose (16 hours home)
    base_indoor_dose = VayuEngine.compute_inhaled_dose(
        pm25_concentration=base_pm25,
        duration_minutes=16 * 60,
        activity="rest_desk",
        indoor=True,
        indoor_mitigation="standard_unfiltered"
    )
    opt_indoor_dose = VayuEngine.compute_inhaled_dose(
        pm25_concentration=base_pm25,
        duration_minutes=16 * 60,
        activity="rest_desk",
        indoor=True,
        indoor_mitigation=req.home_purifier
    )
    indoor_dose_saved = max(0.0, base_indoor_dose - opt_indoor_dose)

    # 4. Heating emissions
    heating_co2_saved = 0.0
    heating_pm_saved = 0.0
    if req.heating_source == "electric_radiant":
        # Replacing 2 hours of outdoor wood fire: ~3.2 kg CO2, 90g PM2.5
        heating_co2_saved = 3.2
        heating_pm_saved = 90.0

    total_pm_dose_saved = round(outdoor_dose_saved + indoor_dose_saved, 1)
    total_co2_saved = round(commute_stats["co2_saved_kg"] + heating_co2_saved, 2)
    cigarettes_avoided = round(total_pm_dose_saved / 22.0, 1)

    return {
        "city": city["name"],
        "total_pm_dose_saved_ug": total_pm_dose_saved,
        "outdoor_dose_saved_ug": round(outdoor_dose_saved, 1),
        "indoor_dose_saved_ug": round(indoor_dose_saved, 1),
        "total_co2_saved_kg": total_co2_saved,
        "commute_co2_saved_kg": commute_stats["co2_saved_kg"],
        "commute_nox_saved_g": commute_stats["nox_saved_g"],
        "heating_co2_saved_kg": heating_co2_saved,
        "heating_pm_saved_g": heating_pm_saved,
        "equivalent_cigarettes_avoided": cigarettes_avoided,
        "health_hazard_risk_reduction_pct": min(95, round((total_pm_dose_saved / (base_outdoor_dose + base_indoor_dose)) * 100))
    }

@app.get("/api/community-ledger")
def get_community_ledger():
    """Returns community pledges, collective savings, and reports."""
    return ledger.get_summary_metrics()

@app.post("/api/community-pledge")
def add_pledge(req: CommunityPledgeRequest):
    """Registers a new community collective action pledge."""
    return ledger.add_pledge(
        req.community,
        req.initiative,
        req.description,
        req.participants,
        req.pm25_avoided_kg,
        req.co2_saved_kg
    )

@app.post("/api/report-violation")
def report_violation(req: ViolationReportRequest):
    """Generates an AI-drafted municipal notice for open burning or dust violation."""
    return ledger.draft_municipal_report(req.location, req.incident_type, req.details)
