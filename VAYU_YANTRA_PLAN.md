# Vāyu Yantra (वायु यंत्र) - GenAI Urban Smog & Clean Air Intelligence Suite
## Comprehensive Implementation Plan & Technical Blueprint

---

### 1. Executive Summary & Problem Context
Severe winter smog in metropolitan areas (e.g., Indo-Gangetic Plains, Delhi-NCR, Mumbai, Lahore, Beijing, Central European valleys) is exacerbated by:
- **Thermal Inversions**: Trapping particulates (PM2.5, PM10, NO2, SO2) close to ground level during cold mornings and late evenings.
- **Indoor Infiltration**: 60–80% of outdoor smog penetrates residential buildings through unsealed openings and natural ventilation.
- **Uncoordinated Family Routines**: Children and elderly exercising or commuting during peak inversion hours (6:00 AM – 9:30 AM), maximizing lung deposition.
- **High Individual Footprint**: Short trips in personal ICE vehicles, inefficient heating, and biomass combustion compounding local toxic loads.

**Vāyu Yantra (वायु यंत्र)** is designed as an agentic, multimodal GenAI-powered assistant tailored specifically to families, housing societies, and urban communities to provide actionable daily smog navigation, scientific indoor air quality hacks, sustainable low-emission alternatives, and an explainable **Direct Impact Engine**.

---

### 2. Core Functional Pillars

```mermaid
flowchart TD
    A["User Input: Location, Family Profile, Housing Type, Daily Routine"] --> B["Vāyu Yantra Core Intelligence Engine"]
    B --> C["1. Micro-AQI & Inversion Forecast"]
    B --> D["2. Routine Optimizer & Smart Rescheduling"]
    B --> E["3. Multimodal Indoor IAQ & DIY Hacker"]
    B --> F["4. Sustainable Lifestyle Alternatives"]
    B --> G["5. Direct Impact & Community Ledger"]
    
    C --> H["Hourly Smog Dispersion Windows"]
    D --> I["Safe Travel, School & Exercise Timing"]
    E --> J["DIY Purifiers, Room Zoning, Seal Audits"]
    F --> K["Low-Emission Heating, Commute, Green Cooking"]
    G --> L["Quantified Dose Savings & Footprint Reduction"]
```

#### Pillar 1: Dynamic Micro-Climate & Inversion Navigation
- **Diurnal Inversion Tracker**: Computes hourly hazard scores based on boundary-layer height, wind speed, relative humidity, and particulate concentration.
- **Safe Exposure Windows**: Identifies optimal hours for mandatory outdoor tasks (typically 12:30 PM to 4:00 PM when solar heating breaks the inversion lid).
- **Vulnerable Cohort Stratification**: Custom thresholds for infants, school kids, seniors, cardiovascular patients, and outdoor workers.

#### Pillar 2: Agentic Low-Emission Routine Synthesizer
- **Smart Commute Harmonization**: Evaluates user travel paths and shifts modes (e.g., electric metro, carpool, shared EV, active transit with N95 filtering) or timing to avoid peak smog congestion corridors.
- **School & Work-from-Home (WFH) Advisory**: Aligns with Graded Response Action Plan (GRAP) phases (I to IV) to suggest proactive WFH and indoor study schedules.
- **Clean Air Corridor Router**: Recommends routes with higher tree cover, lower diesel truck density, and fewer traffic bottlenecks.

#### Pillar 3: Indoor Air Quality (IAQ) Scientific Hacks
- **DIY High-Efficiency Solutions**: Blueprints for Corsi-Rosenthal boxes, MERV-13/HEPA retrofits with household exhaust/pedestal fans at 1/10th commercial purifier costs.
- **Ventilation Window Optimization**: Precise algorithmic guidance on when to seal windows (during dawn inversions) vs. when to execute rapid cross-ventilation (afternoon sunny spells) to flush indoor CO2 without trapping particulate smog.
- **Indoor Source Abatement**: Hacks for minimizing indoor PM generation (e.g., cooking exhaust protocols, wet-mopping vs dry sweeping, eliminating paraffin candles/incense).
- **Biophilic Phytoremediation**: Placement guide for NASA-verified air-purifying plants (Areca Palm, Sansevieria, Peace Lily) tailored to room volume and light levels.

#### Pillar 4: Sustainable Low-Emission Community Alternatives
- **Community Clean-Heat Transition**: Alternatives to solid fuel/wood burning for security guards, street vendors, and housing gates (e.g., community electric warming stations, solar thermal, infrared radiant heaters).
- **Localized Waste & Stubble Alerts**: Citizen reporting tool that generates AI-drafted notices for municipal action on open waste burning or construction dust violations.
- **Hyper-Local Green Substitutions**: Electric induction cooking alternatives, carpool matching for residential societies, and group purchase coordination for certified HEPA/N95 supplies.

#### Pillar 5: Explainable Direct Impact Engine & Community Ledger
The core differentiator of Vāyu Yantra is that it doesn't merely give advice—it calculates and visualizes the direct mathematical impact of choices:
- **Inhaled Dose Avoided**:
  $$\Delta \text{Dose}_{\text{PM}_{2.5}} (\mu\text{g}) = \sum \left( C_{\text{outdoor}} \times V_E \times t_{\text{avoided}} \times (1 - \eta_{\text{filter}}) \right)$$
  *(where $V_E$ is ventilation/breathing rate in $\text{m}^3/\text{min}$, $t$ is exposure duration, $\eta$ is filtration efficiency).*
- **Carbon & Toxic Emissions Prevented**:
  $$\text{CO}_{2\text{e}} \text{ Saved} = d_{\text{commute}} \times (\text{EF}_{\text{ICE}} - \text{EF}_{\text{Transit}})$$
  $$\text{NO}_x / \text{PM}_{10} \text{ offset calculated per kilometer and energy source}.$$
- **Respiratory Health Hazard Index (RHHI)**: Quantified reduction in acute broncho-constriction and inflammatory exposure risk.
- **Community Aggregation**: Cumulative kilograms of particulates avoided across a housing society or neighborhood.

---

### 3. GenAI Architecture & Multimodal Pipeline

1. **Vāyu Mitra (Conversational AI Copilot)**:
   - System prompts grounded in pulmonary health research, WHO/CPCB air quality standards, and atmospheric physics.
   - Structured JSON output schemas ensuring verifiable, hallucination-free numerical recommendations.
   - Streaming conversational responses with context retention across multi-turn lifestyle discussions.

2. **Multimodal Room & Habit Diagnostic Scanner**:
   - Accepts image uploads or descriptions of rooms (windows, doors, cooking spaces) to detect airflow bottlenecks, dust accumulation zones, and unsealed air gaps.
   - Generates an annotated "IAQ Protection Blueprint".

3. **GenAI Plan Generator**:
   - Generates personalized 24-hour **"Family Clean Air Action Calendars"** exportable to PDF/print.
   - Produces customized alerts for high-risk smog spikes.

---

### 4. System & Tech Stack Specification

| Component | Technology | Rationale |
|---|---|---|
| **Backend** | Python 3.11 (FastAPI / Starlette + Uvicorn or built-in robust server) | High-speed asynchronous API handling, scientific calculations, seamless GenAI integrations. |
| **Frontend** | Modern Interactive Single Page Dashboard (HTML5 / Modern Vanilla JS + Tailwind CSS + Glassmorphism UI + Chart.js) | Zero-friction, ultra-fast load times, fully responsive for desktop & mobile, interactive charts & sliders. |
| **Generative AI** | Google Gemini API + Hybrid Fallback Intelligent Reasoning Agent | Multimodal vision & reasoning, structured outputs, instant responses. |
| **Mathematical Models** | Empirical Particulate Inhalation & EPA/CPCB emission factor models | Accurate, defensible impact numbers for users and communities. |
| **Export Engine** | Client-side & Server-side Clean Air Dossier / PDF export | Allows families to print out their daily smog schedule or share with their apartment association. |

---

### 5. Detailed Execution Roadmap

- **Phase 1: Project Setup & Core Mathematical Engine**
  - Initialize workspace repository with structured modular architecture.
  - Implement particulate exposure models, emissions calculator, and meteorological inversion heuristics.
  - Build pre-configured profiles (Tier-1 megacities Delhi/NCR, Mumbai, Kolkata, Lahore, and customizable global cities).

- **Phase 2: Backend API & GenAI Agent Services**
  - Implement `vayu_engine.py` with GenAI prompt pipelines, dynamic routine re-scheduler, IAQ hack generator, and community ledger.
  - Create RESTful endpoints (`/api/aqi-status`, `/api/optimize-routine`, `/api/iaq-hacks`, `/api/calculate-impact`, `/api/community-ledger`, `/api/multimodal-audit`).

- **Phase 3: High-End Web Interface & Dashboard**
  - Sleek, modern dashboard with dark/light atmospheric glassmorphism, dynamic AQI status indicator, interactive diurnal forecast timeline.
  - Interactive "What-If" Impact Simulator with real-time sliders and animated metric cards.
  - Interactive Room IAQ Optimizer & DIY Corsi-Rosenthal Box Interactive Builder with step-by-step assembly guide.
  - Community Action Hub with local initiative tracking and shared footprint meters.

- **Phase 4: Testing, Verification & Production Packaging**
  - End-to-end API and UI tests.
  - Verification of mathematical consistency in dose savings and emission offsets.
  - Seamless one-command launcher (`run_vayu.py`).
