# Vāyu Yantra (वायु यंत्र) 🌬️
### GenAI Urban Winter Smog Navigation & Clean Air Intelligence Suite for Families & Communities

[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-Production-emerald.svg)](https://fastapi.tiangolo.com)
[![GenAI](https://img.shields.io/badge/GenAI-Gemini%20Flash-cyan.svg)](https://deepmind.google/technologies/gemini/)
[![Air Quality](https://img.shields.io/badge/AQI-Inversion%20Model-rose.svg)](#)

---

## 🌟 Overview
**Vāyu Yantra (वायु यंत्र)** is a high-performance, GenAI-powered winter smog navigation and mitigation application engineered specifically for families and urban residential communities navigating severe air pollution crises (such as the winter thermal inversions across Delhi-NCR, Lahore, and other urban basins).

Unlike generic weather or AQI apps that merely show a high number, Vāyu Yantra provides:
1. **Diurnal Inversion Navigation**: Forecasts the exact hourly boundary layer rise and collapse, identifying safe outdoor exposure windows (13:00 - 16:30) vs. hazardous inversion traps (06:00 - 09:30).
2. **GenAI Routine Resynthesizer**: Re-schedules daily routines (exercise, school drop, commute, ventilation) to minimize microscopic alveolar lung deposition ($\mu\text{g } \text{PM}_{2.5}$) by up to 95%.
3. **Indoor Air Quality (IAQ) & DIY Purifier Lab**: Generates room-specific CADR requirements and blueprints for building **Corsi-Rosenthal boxes** for under ₹2,800 (saving ₹15,000+ vs commercial purifiers) with 5 Air Changes per Hour (ACH).
4. **Direct Impact Simulator**: Interactive real-time sliders showing exact $\text{PM}_{2.5}$ dose prevented, $\text{kg CO}_2\text{e}$ offset, and cigarette toxic equivalency avoided.
5. **Vāyu Mitra (वायु मित्र) Conversational Copilot**: Context-aware pulmonary and micro-climate AI assistant with specialized guidance for infants, asthmatics, and seniors.
6. **Community Clean Air Ledger & Grievance Generator**: Aggregates community-level initiatives (electric warmers for security guards, EV carpools) and produces AI-drafted legal notices for municipal enforcement against illegal waste burning.

---

## 🚀 Quick Start

### 1. Requirements
- Python 3.10+
- Installed libraries: `fastapi`, `uvicorn`, `requests` (already installed)

### 2. Launch the Application
Run from the root directory:
```bash
python run_vayu.py
```

Open your browser at:
**[http://localhost:8000](http://localhost:8000)**

---

## 🔬 Mathematical & Atmospheric Models

### 1. Inhaled Dose Inhalation Model
$$\Delta \text{Dose}_{\text{PM}_{2.5}} (\mu\text{g}) = \sum \left( C_{\text{eff}} \times V_E \times t \times (1 - \eta_{\text{mask}}) \right)$$
- $C_{\text{eff}}$: Ambient outdoor or indoor infiltrated particulate concentration ($\mu\text{g/m}^3$)
- $V_E$: Activity-dependent minute ventilation rate (e.g. $0.052 \text{ m}^3/\text{min}$ during jogging vs $0.010 \text{ m}^3/\text{min}$ at desk)
- $t$: Duration in minutes
- $\eta_{\text{mask}}$: Filtration efficiency (N95: 95%, Surgical: 45%, Cloth: 20%)

### 2. Diurnal Boundary Layer & Thermal Inversion
Atmospheric mixing height ($H_{\text{BL}}$) collapses to $180\text{ m} - 240\text{ m}$ during night and dawn radiational cooling, concentrating toxic vehicular and stubble smoke close to breathing height. Solar irradiation between 13:00 and 16:30 expands $H_{\text{BL}}$ to $800\text{ m} - 1000\text{ m}$, creating a natural dispersion window.

### 3. Corsi-Rosenthal Clean Air Delivery Rate (CADR)
$$\text{CADR}_{\text{required}} (\text{CFM}) = \frac{\text{Room Volume }(\text{ft}^3) \times \text{Target ACH}}{60}$$
A DIY Corsi-Rosenthal box utilizing 4x MERV-13 filters and a 20" box fan delivers $\approx 480 \text{ CFM}$, providing 5 ACH in rooms up to 570 sq.ft.

---

## 📁 Repository Structure
```
├── backend/
│   ├── app.py                 # FastAPI endpoints & static routing
│   ├── vayu_engine.py         # Diurnal inversion, dosimetry & emission math
│   ├── genai_assistant.py     # GenAI copilot, routine synthesis, room audit
│   ├── community_ledger.py    # Community initiatives & municipal reporting
│   └── test_engine.py         # Verification & unit tests
├── static/
│   ├── index.html             # Responsive Glassmorphic Single Page App
│   ├── css/
│   │   └── style.css          # Styling & printable Clean Air Dossier format
│   └── js/
│       └── app.js             # Chart.js graphs, dynamic sliders & API bridge
├── run_vayu.py                # Single-command server starter
├── VAYU_YANTRA_PLAN.md        # Approved architectural blueprint
└── README.md                  # Comprehensive guide
```
