"""
Vāyu Yantra Unit & Verification Test Suite
Directly tests physics formulas, inversion diurnal models, dose calculations,
Corsi-Rosenthal engineering, and GenAI Copilot synthesis.
"""

from backend.vayu_engine import VayuEngine, CITY_PROFILES
from backend.genai_assistant import GenAIAssistant
from backend.community_ledger import CommunityLedger

def test_diurnal_curve():
    curve = VayuEngine.calculate_diurnal_curve("delhi_anand_vihar")
    assert len(curve) == 24, "Should return 24 hours of forecast"
    # Afternoon window (14:00) should have lower PM2.5 than morning peak (07:00)
    pm_morning = next(c["pm25"] for c in curve if c["hour"] == 7)
    pm_afternoon = next(c["pm25"] for c in curve if c["hour"] == 14)
    assert pm_afternoon < pm_morning, f"Afternoon PM2.5 ({pm_afternoon}) must be lower than morning ({pm_morning})"
    print(f"PASS: Diurnal curve verified. Morning peak: {pm_morning} ug/m3, Afternoon trough: {pm_afternoon} ug/m3")

def test_dose_calculation():
    # Exercising in peak smog vs sitting indoors with DIY CR box
    heavy_outdoor_dose = VayuEngine.compute_inhaled_dose(
        pm25_concentration=350,
        duration_minutes=60,
        activity="exercise_jogging",
        mask_protection="none",
        indoor=False
    )
    indoor_cr_dose = VayuEngine.compute_inhaled_dose(
        pm25_concentration=350,
        duration_minutes=60,
        activity="rest_desk",
        mask_protection="none",
        indoor=True,
        indoor_mitigation="diy_corsi_rosenthal"
    )
    assert heavy_outdoor_dose > indoor_cr_dose * 15, "Indoor CR filtration should reduce dose drastically"
    print(f"PASS: Inhaled dose verified. Outdoor Jogging: {heavy_outdoor_dose} ug, Indoor CR Box: {indoor_cr_dose} ug")

def test_cr_box_specs():
    specs = VayuEngine.calculate_diy_corsi_rosenthal_specs(15, 12, 10, 5.0)
    assert specs["required_cadr_cfm"] > 0
    assert specs["estimated_diy_cost_inr"] < specs["commercial_purifier_cost_inr"]
    print(f"PASS: DIY CR Box Specs verified. CADR: {specs['required_cadr_cfm']} CFM, Savings: Rs. {specs['cost_savings_inr']}")

def test_genai_routine_optimization():
    assistant = GenAIAssistant()
    routine = [
        {"hour": 7, "activity": "Morning Jog", "duration_minutes": 45, "is_outdoor": True},
        {"hour": 8, "activity": "Solo Diesel Car Commute", "duration_minutes": 45, "is_outdoor": False, "commute_km": 15, "commute_mode": "diesel_car_solo"},
        {"hour": 14, "activity": "Desk Work", "duration_minutes": 180, "is_outdoor": False}
    ]
    res = assistant.optimize_daily_routine(routine, "delhi_anand_vihar")
    assert res["total_saved_dose_ug"] > 0
    assert res["dose_reduction_percent"] > 40
    print(f"PASS: GenAI Routine Optimization verified. Dose saved: {res['total_saved_dose_ug']} ug ({res['dose_reduction_percent']}%), CO2 saved: {res['co2_saved_kg']} kg")

def test_room_audit():
    assistant = GenAIAssistant()
    audit = assistant.multimodal_room_audit(
        room_name="Children Study Room",
        length_ft=14,
        width_ft=11,
        has_ac=True,
        window_count=2,
        cooking_source="lpg_gas",
        carpet_present=True,
        plants_present=1
    )
    assert len(audit["vulnerabilities"]) > 0
    assert len(audit["action_plan"]) > 0
    print(f"PASS: Multimodal Room Audit verified. Vulnerabilities: {len(audit['vulnerabilities'])}, IAQ Score: {audit['iaq_protection_score']}")

def test_community_ledger():
    ledger = CommunityLedger()
    metrics = ledger.get_summary_metrics()
    assert metrics["total_participating_families"] > 0
    assert metrics["total_pm25_avoided_kg"] > 0
    print(f"PASS: Community Ledger verified. Total Families: {metrics['total_participating_families']}, Total PM2.5 Avoided: {metrics['total_pm25_avoided_kg']} kg")

if __name__ == "__main__":
    test_diurnal_curve()
    test_dose_calculation()
    test_cr_box_specs()
    test_genai_routine_optimization()
    test_room_audit()
    test_community_ledger()
    print("\nALL SCIENTIFIC & GENAI ENGINE TESTS PASSED!")
