"""
Vāyu Yantra (वायु यंत्र) - Scientific Air Quality, Inversion & Emission Impact Engine
Implements atmospheric boundary layer diurnal cycles, particulate inhalation dosimetry,
and life-cycle urban emission mitigation models.
"""

from typing import Dict, List, Any, Optional
import math
import datetime

# Representative Megacity Profiles with seasonal winter baseline dynamics
CITY_PROFILES: Dict[str, Dict[str, Any]] = {
    "delhi_anand_vihar": {
        "name": "Delhi NCR (Anand Vihar Hotspot)",
        "base_pm25": 385,
        "base_pm10": 490,
        "base_no2": 88,
        "base_co": 2.4,
        "temp_min": 7,
        "temp_max": 21,
        "humidity_avg": 78,
        "wind_speed_avg": 3.8,  # km/h (stagnant)
        "inversion_severity": "Extreme",
        "grap_stage": "Stage IV (Severe+)"
    },
    "delhi_central": {
        "name": "Delhi (Connaught Place / Lodhi)",
        "base_pm25": 245,
        "base_pm10": 340,
        "base_no2": 62,
        "base_co": 1.6,
        "temp_min": 8,
        "temp_max": 22,
        "humidity_avg": 70,
        "wind_speed_avg": 5.2,
        "inversion_severity": "High",
        "grap_stage": "Stage III (Severe)"
    },
    "gurugram_cybercity": {
        "name": "Gurugram (Cyber City / Sector 54)",
        "base_pm25": 280,
        "base_pm10": 375,
        "base_no2": 74,
        "base_co": 1.9,
        "temp_min": 7,
        "temp_max": 22,
        "humidity_avg": 72,
        "wind_speed_avg": 4.5,
        "inversion_severity": "Very High",
        "grap_stage": "Stage III (Severe)"
    },
    "noida_sec62": {
        "name": "Noida (Sector 62 / Expressway)",
        "base_pm25": 320,
        "base_pm10": 420,
        "base_no2": 79,
        "base_co": 2.1,
        "temp_min": 8,
        "temp_max": 22,
        "humidity_avg": 75,
        "wind_speed_avg": 4.0,
        "inversion_severity": "Very High",
        "grap_stage": "Stage IV (Severe+)"
    },
    "lahore_gulberg": {
        "name": "Lahore (Gulberg / Mall Road)",
        "base_pm25": 360,
        "base_pm10": 460,
        "base_no2": 82,
        "base_co": 2.2,
        "temp_min": 6,
        "temp_max": 20,
        "humidity_avg": 82,
        "wind_speed_avg": 3.2,
        "inversion_severity": "Extreme",
        "grap_stage": "Emergency"
    },
    "mumbai_bandra": {
        "name": "Mumbai (Bandra-Kurla Complex)",
        "base_pm25": 142,
        "base_pm10": 210,
        "base_no2": 52,
        "base_co": 1.1,
        "temp_min": 19,
        "temp_max": 31,
        "humidity_avg": 65,
        "wind_speed_avg": 8.5,
        "inversion_severity": "Moderate",
        "grap_stage": "Stage II (Very Poor)"
    },
    "kolkata_maidan": {
        "name": "Kolkata (Maidan / Rabindra Bharati)",
        "base_pm25": 195,
        "base_pm10": 280,
        "base_no2": 58,
        "base_co": 1.4,
        "temp_min": 14,
        "temp_max": 27,
        "humidity_avg": 76,
        "wind_speed_avg": 5.0,
        "inversion_severity": "High",
        "grap_stage": "Stage II (Very Poor)"
    }
}

# Inhalation ventilation rates by activity (m3/minute)
VENTILATION_RATES = {
    "sleep": 0.007,           # 7 L/min
    "rest_desk": 0.010,       # 10 L/min
    "light_chores": 0.015,     # 15 L/min
    "walking_commute": 0.024, # 24 L/min
    "exercise_jogging": 0.052 # 52 L/min
}

# Emission factors (grams per passenger-kilometer)
EMISSION_FACTORS = {
    "diesel_car_solo": {"co2": 195.0, "nox": 0.72, "pm10": 0.075},
    "petrol_car_solo": {"co2": 175.0, "nox": 0.38, "pm10": 0.030},
    "cng_car_solo": {"co2": 135.0, "nox": 0.28, "pm10": 0.012},
    "carpool_3person": {"co2": 58.0, "nox": 0.12, "pm10": 0.010},
    "electric_metro": {"co2": 26.0, "nox": 0.02, "pm10": 0.002},
    "electric_bus": {"co2": 32.0, "nox": 0.03, "pm10": 0.004},
    "two_wheeler_petrol": {"co2": 68.0, "nox": 0.22, "pm10": 0.025},
    "electric_two_wheeler": {"co2": 18.0, "nox": 0.01, "pm10": 0.001},
    "walking_cycle": {"co2": 0.0, "nox": 0.0, "pm10": 0.0}
}


class VayuEngine:
    """Core physics and simulation engine for air quality navigation."""

    @staticmethod
    def calculate_diurnal_curve(city_key: str = "delhi_anand_vihar") -> List[Dict[str, Any]]:
        """
        Simulates 24-hour diurnal atmospheric boundary layer and PM2.5 curve.
        Captures the morning thermal inversion trap (6am-9am) and afternoon solar breakout (1pm-4pm).
        """
        city = CITY_PROFILES.get(city_key, CITY_PROFILES["delhi_anand_vihar"])
        base_pm25 = city["base_pm25"]

        hourly_forecast = []
        for hour in range(24):
            # Diurnal factor modeling boundary layer height & traffic emissions:
            # Morning peak: 6am - 9am (inversion + morning commute)
            # Afternoon trough: 1pm - 4pm (boundary layer expansion due to solar heating)
            # Night peak: 8pm - 11pm (cooling ground, heavy commercial truck entry, biomass burning)
            if 0 <= hour < 5:
                # Nighttime accumulation
                diurnal_mult = 1.05 + 0.05 * math.sin((hour / 5.0) * math.pi)
                bl_height = 220 + hour * 10
                safety_tag = "High Risk (Inversion Layer)"
            elif 5 <= hour <= 9:
                # Morning peak smog trap
                progress = (hour - 5) / 4.0
                diurnal_mult = 1.15 + 0.35 * math.sin(progress * math.pi)
                bl_height = 180 + progress * 80
                safety_tag = "Hazardous Peak Inversion"
            elif 10 <= hour <= 12:
                # Transition & solar warming starts breaking inversion
                progress = (hour - 10) / 3.0
                diurnal_mult = 1.25 - progress * 0.45
                bl_height = 260 + progress * 350
                safety_tag = "Moderate Exposure"
            elif 13 <= hour <= 16:
                # Optimum window: maximum boundary layer mixing
                progress = (hour - 13) / 3.0
                diurnal_mult = 0.70 + 0.05 * math.sin(progress * math.pi)
                bl_height = 750 + progress * 200
                safety_tag = "Optimal Clean Air Window"
            elif 17 <= hour <= 21:
                # Evening re-inversion + rush hour
                progress = (hour - 17) / 4.0
                diurnal_mult = 0.85 + 0.40 * math.sin(progress * math.pi)
                bl_height = 800 - progress * 550
                safety_tag = "Severe Evening Re-inversion"
            else:
                # Late night
                diurnal_mult = 1.10
                bl_height = 240
                safety_tag = "High Risk Night Trap"

            pm25 = round(base_pm25 * diurnal_mult)
            pm10 = round(pm25 * 1.35)
            no2 = round(city["base_no2"] * (0.8 + 0.4 * diurnal_mult))
            aqi = VayuEngine.pm25_to_aqi(pm25)

            # Recommended action per hour
            if 13 <= hour <= 16:
                action_advice = "Safe for outdoor errands, rapid home cross-ventilation (15 mins), school pickup."
                can_cross_ventilate = True
            elif 6 <= hour <= 9:
                action_advice = "STRICT INDOOR: Inversion lid trapping toxic particulate. Keep windows sealed, run DIY/HEPA purifiers."
                can_cross_ventilate = False
            elif 18 <= hour <= 21:
                action_advice = "Heavy diesel & cooling ground smog spike. Wear N95 if outdoors; shift workout indoors."
                can_cross_ventilate = False
            else:
                action_advice = "Maintain sealed indoor environment. Run low-noise bedroom purifier."
                can_cross_ventilate = False

            hourly_forecast.append({
                "hour": hour,
                "time_label": f"{hour:02d}:00",
                "pm25": pm25,
                "pm10": pm10,
                "no2": no2,
                "aqi": aqi,
                "category": VayuEngine.get_aqi_category(aqi),
                "boundary_layer_height_m": round(bl_height),
                "safety_tag": safety_tag,
                "action_advice": action_advice,
                "can_cross_ventilate": can_cross_ventilate
            })

        return hourly_forecast

    @staticmethod
    def pm25_to_aqi(pm25: float) -> int:
        """Converts PM2.5 concentration (ug/m3) to Indian/US CPCB equivalent AQI."""
        breakpoints = [
            (0, 30, 0, 50),
            (31, 60, 51, 100),
            (61, 90, 101, 200),
            (91, 120, 201, 300),
            (121, 250, 301, 400),
            (250, 500, 401, 500)
        ]
        for c_low, c_high, i_low, i_high in breakpoints:
            if c_low <= pm25 <= c_high:
                return round(((i_high - i_low) / (c_high - c_low)) * (pm25 - c_low) + i_low)
        return min(500, round(400 + (pm25 - 250) * 0.4))

    @staticmethod
    def get_aqi_category(aqi: int) -> Dict[str, str]:
        """Returns standard CPCB AQI classification with color code."""
        if aqi <= 50:
            return {"label": "Good", "color": "#10b981", "badge": "bg-emerald-500"}
        elif aqi <= 100:
            return {"label": "Satisfactory", "color": "#84cc16", "badge": "bg-lime-500"}
        elif aqi <= 200:
            return {"label": "Moderate", "color": "#f59e0b", "badge": "bg-amber-500"}
        elif aqi <= 300:
            return {"label": "Poor", "color": "#f97316", "badge": "bg-orange-500"}
        elif aqi <= 400:
            return {"label": "Very Poor", "color": "#ef4444", "badge": "bg-red-500"}
        else:
            return {"label": "Severe / Hazardous", "color": "#7f1d1d", "badge": "bg-rose-900"}

    @staticmethod
    def compute_inhaled_dose(
        pm25_concentration: float,
        duration_minutes: float,
        activity: str = "rest_desk",
        mask_protection: str = "none",
        indoor: bool = True,
        indoor_mitigation: str = "standard_unfiltered"
    ) -> float:
        """
        Calculates inhaled PM2.5 dose in micrograms (ug).
        Dose = C_eff * V_E * t * (1 - eta_mask)
        """
        ve = VENTILATION_RATES.get(activity, 0.010)  # m3/min
        
        # Effective air concentration factoring indoor filtration
        if indoor:
            # Infiltration factors:
            # standard_unfiltered: 0.72 of outdoor
            # sealed_taped: 0.38 of outdoor
            # diy_corsi_rosenthal: 0.12 of outdoor (88% reduction)
            # certified_hepa: 0.07 of outdoor (93% reduction)
            ratios = {
                "standard_unfiltered": 0.72,
                "sealed_taped": 0.38,
                "diy_corsi_rosenthal": 0.12,
                "certified_hepa": 0.07
            }
            c_eff = pm25_concentration * ratios.get(indoor_mitigation, 0.72)
        else:
            c_eff = pm25_concentration

        # Mask efficiency
        mask_eff = {
            "none": 0.0,
            "cloth": 0.20,
            "surgical": 0.45,
            "n95_ffp2": 0.95
        }.get(mask_protection, 0.0)

        inhaled_ug = c_eff * ve * duration_minutes * (1.0 - mask_eff)
        return round(inhaled_ug, 2)

    @staticmethod
    def calculate_commute_comparison(
        distance_km: float,
        current_mode: str = "diesel_car_solo",
        alternative_mode: str = "electric_metro"
    ) -> Dict[str, Any]:
        """Calculates carbon and toxic emissions saved by mode switching."""
        curr = EMISSION_FACTORS.get(current_mode, EMISSION_FACTORS["diesel_car_solo"])
        alt = EMISSION_FACTORS.get(alternative_mode, EMISSION_FACTORS["electric_metro"])

        co2_saved_kg = max(0.0, (curr["co2"] - alt["co2"]) * distance_km / 1000.0)
        nox_saved_g = max(0.0, (curr["nox"] - alt["nox"]) * distance_km)
        pm10_saved_g = max(0.0, (curr["pm10"] - alt["pm10"]) * distance_km)

        return {
            "distance_km": distance_km,
            "current_mode": current_mode,
            "alternative_mode": alternative_mode,
            "co2_saved_kg": round(co2_saved_kg, 3),
            "nox_saved_g": round(nox_saved_g, 2),
            "pm10_saved_g": round(pm10_saved_g, 3),
            "equivalent_trees_month": round(co2_saved_kg / 1.75, 2)
        }

    @staticmethod
    def calculate_diy_corsi_rosenthal_specs(
        room_length_ft: float,
        room_width_ft: float,
        room_height_ft: float = 10.0,
        target_ach: float = 5.0
    ) -> Dict[str, Any]:
        """
        Calculates engineering requirements for DIY Corsi-Rosenthal box or HEPA retrofit:
        Room volume, required Clean Air Delivery Rate (CADR in CFM), and filter sizing.
        """
        room_volume_cu_ft = room_length_ft * room_width_ft * room_height_ft
        # Required CADR (CFM) = (Room Volume * ACH) / 60
        required_cadr_cfm = round((room_volume_cu_ft * target_ach) / 60.0)
        
        # Standard 20" box fan delivers ~1000 CFM unrestricted, ~450-550 CFM through 4x MERV-13 filters
        cr_box_cadr_estimated = 480
        boxes_needed = max(1, math.ceil(required_cadr_cfm / cr_box_cadr_estimated))

        cost_diy_inr = 2800 * boxes_needed
        commercial_equivalent_inr = 18000 * boxes_needed
        savings_inr = commercial_equivalent_inr - cost_diy_inr

        return {
            "room_area_sqft": round(room_length_ft * room_width_ft),
            "room_volume_cu_ft": round(room_volume_cu_ft),
            "target_ach": target_ach,
            "required_cadr_cfm": required_cadr_cfm,
            "cr_boxes_needed": boxes_needed,
            "filters_needed": 4 * boxes_needed,
            "filter_rating_recommended": "MERV-13 / F7 Pleated (or H11 HEPA Retrofit)",
            "estimated_diy_cost_inr": cost_diy_inr,
            "commercial_purifier_cost_inr": commercial_equivalent_inr,
            "cost_savings_inr": savings_inr,
            "savings_percentage": round((savings_inr / commercial_equivalent_inr) * 100),
            "pm25_reduction_estimated_percent": 88
        }
