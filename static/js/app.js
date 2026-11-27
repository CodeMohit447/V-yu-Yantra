/**
 * Vāyu Yantra (वायु यंत्र) - Frontend Application Logic
 * Manages Diurnal Inversion Chart, GenAI Routine Optimizer, IAQ Audit,
 * Real-Time What-If Simulator, and Copilot Chat.
 */

// Application State
let currentCityKey = "delhi_anand_vihar";
let diurnalChartInstance = null;
let cityDatabase = {};
let defaultRoutineItems = [
    { hour: 7, activity: "Morning Jog / Brisk Walk in Park", duration_minutes: 45, is_outdoor: true, commute_km: 0, commute_mode: "none" },
    { hour: 8, activity: "Drive to Office (Solo Diesel Car)", duration_minutes: 45, is_outdoor: false, commute_km: 18, commute_mode: "diesel_car_solo" },
    { hour: 9, activity: "Open Windows for Morning Fresh Air", duration_minutes: 30, is_outdoor: false, commute_km: 0, commute_mode: "none" },
    { hour: 14, activity: "Lunch Desk Work / Indoor Meeting", duration_minutes: 60, is_outdoor: false, commute_km: 0, commute_mode: "none" },
    { hour: 19, activity: "Evening Commute Return (Solo Diesel)", duration_minutes: 50, is_outdoor: false, commute_km: 18, commute_mode: "diesel_car_solo" },
    { hour: 20, activity: "Outdoor Local Grocery & Street Food Run", duration_minutes: 30, is_outdoor: true, commute_km: 2, commute_mode: "none" }
];

// Initialize on Load
document.addEventListener("DOMContentLoaded", async () => {
    await fetchCities();
    await loadDiurnalData();
    renderRoutineInputs();
    runRoutineOptimization(); // Auto-optimize default routine on first load
    runIaqAudit();            // Auto-audit default room
    updateSimulator();        // Auto-run simulator
    loadCommunityData();
});

// Tab Switching
function switchTab(tabId) {
    document.querySelectorAll(".tab-pane").forEach(el => el.classList.add("hidden"));
    document.querySelectorAll(".tab-btn").forEach(el => el.classList.remove("active"));

    const targetPane = document.getElementById(`pane-${tabId}`);
    const targetBtn = document.getElementById(`tab-${tabId}`);

    if (targetPane) targetPane.classList.remove("hidden");
    if (targetBtn) targetBtn.classList.add("active");

    if (tabId === "radar" && diurnalChartInstance) {
        diurnalChartInstance.resize();
    }
}

// 1. Fetch Cities
async function fetchCities() {
    try {
        const res = await fetch("/api/cities");
        const data = await res.json();
        cityDatabase = data.cities;
        
        const citySelect = document.getElementById("citySelect");
        citySelect.innerHTML = "";
        
        for (const [key, city] of Object.entries(cityDatabase)) {
            const opt = document.createElement("option");
            opt.value = key;
            opt.textContent = city.name;
            if (key === currentCityKey) opt.selected = true;
            citySelect.appendChild(opt);
        }

        citySelect.addEventListener("change", (e) => {
            currentCityKey = e.target.value;
            loadDiurnalData();
            runRoutineOptimization();
            updateSimulator();
        });
    } catch (err) {
        console.error("Error loading cities:", err);
    }
}

// 2. Diurnal Smog Radar & Chart
async function loadDiurnalData() {
    try {
        const res = await fetch(`/api/diurnal-curve?city_key=${currentCityKey}`);
        const data = await res.json();
        const city = data.city;
        const curve = data.hourly_data;

        // Update header & badges
        const curHour = new Date().getHours();
        const currentData = curve[curHour] || curve[8];

        document.getElementById("headerAqiText").textContent = `AQI ${currentData.aqi} • ${currentData.category.label}`;
        document.getElementById("grapStage").textContent = `GRAP: ${city.grap_stage}`;
        document.getElementById("cardPm25").textContent = `${currentData.pm25} µg/m³`;
        document.getElementById("cardPm10").textContent = `${currentData.pm10} µg/m³`;
        document.getElementById("cardTempHum").textContent = `${city.temp_min}°C–${city.temp_max}°C / ${city.humidity_avg}%`;
        document.getElementById("cardWind").textContent = `${city.wind_speed_avg} km/h`;
        document.getElementById("curBlHeight").textContent = `${currentData.boundary_layer_height_m} m (${currentData.safety_tag.split(" ")[0]})`;

        renderDiurnalChart(curve);
        renderHourlyGuidance(curve);
    } catch (err) {
        console.error("Error loading diurnal data:", err);
    }
}

function renderDiurnalChart(curve) {
    const ctx = document.getElementById("diurnalChart").getContext("2d");
    const labels = curve.map(c => c.time_label);
    const pm25Values = curve.map(c => c.pm25);
    const blHeights = curve.map(c => c.boundary_layer_height_m);

    if (diurnalChartInstance) {
        diurnalChartInstance.destroy();
    }

    diurnalChartInstance = new Chart(ctx, {
        type: "line",
        data: {
            labels: labels,
            datasets: [
                {
                    label: "PM2.5 Concentration (µg/m³)",
                    data: pm25Values,
                    borderColor: "#ef4444",
                    backgroundColor: "rgba(239, 68, 68, 0.15)",
                    borderWidth: 3,
                    fill: true,
                    tension: 0.35,
                    yAxisID: "y"
                },
                {
                    label: "Atmospheric Boundary Layer Height (m)",
                    data: blHeights,
                    borderColor: "#10b981",
                    borderDash: [5, 5],
                    borderWidth: 2,
                    fill: false,
                    tension: 0.35,
                    yAxisID: "y1"
                }
            ]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            interaction: {
                mode: "index",
                intersect: false
            },
            plugins: {
                legend: {
                    labels: { color: "#94a3b8", font: { size: 11, family: "Plus Jakarta Sans" } }
                },
                tooltip: {
                    backgroundColor: "#0f172a",
                    titleColor: "#f1f5f9",
                    bodyColor: "#cbd5e1",
                    borderColor: "#334155",
                    borderWidth: 1
                }
            },
            scales: {
                x: {
                    grid: { color: "#1e293b" },
                    ticks: { color: "#64748b", font: { size: 10 } }
                },
                y: {
                    type: "linear",
                    display: true,
                    position: "left",
                    title: { display: true, text: "PM2.5 (µg/m³)", color: "#ef4444", font: { size: 11 } },
                    grid: { color: "#1e293b" },
                    ticks: { color: "#ef4444" }
                },
                y1: {
                    type: "linear",
                    display: true,
                    position: "right",
                    title: { display: true, text: "Boundary Layer (m)", color: "#10b981", font: { size: 11 } },
                    grid: { drawOnChartArea: false },
                    ticks: { color: "#10b981" }
                }
            }
        }
    });
}

function renderHourlyGuidance(curve) {
    const list = document.getElementById("hourlyGuidanceList");
    list.innerHTML = "";

    // Show 6 representative time slots across the diurnal cycle
    const sampleHours = [6, 8, 11, 14, 18, 21];
    sampleHours.forEach(h => {
        const item = curve[h];
        const card = document.createElement("div");
        const isOpt = item.can_cross_ventilate;
        card.className = `p-3 rounded-xl border text-xs space-y-1.5 ${
            isOpt 
                ? "bg-emerald-950/20 border-emerald-800/60 text-emerald-200" 
                : "bg-slate-900/60 border-slate-800 text-slate-300"
        }`;
        
        card.innerHTML = `
            <div class="flex items-center justify-between">
                <span class="font-bold font-mono ${isOpt ? 'text-emerald-400' : 'text-slate-200'}">${item.time_label}</span>
                <span class="px-2 py-0.5 rounded text-[10px] font-semibold ${item.category.badge} text-white">${item.category.label}</span>
            </div>
            <div class="flex items-center justify-between text-[11px] text-slate-400">
                <span>PM2.5: <b class="text-white">${item.pm25} µg/m³</b></span>
                <span>Layer: <b class="text-emerald-400">${item.boundary_layer_height_m}m</b></span>
            </div>
            <p class="text-[11px] leading-tight text-slate-300">${item.action_advice}</p>
        `;
        list.appendChild(card);
    });
}

// 3. AI Routine Optimizer
function renderRoutineInputs() {
    const container = document.getElementById("routineInputTable");
    container.innerHTML = "";

    defaultRoutineItems.forEach((item, idx) => {
        const row = document.createElement("div");
        row.className = "flex flex-wrap items-center gap-2 p-2.5 rounded-xl bg-slate-950/60 border border-slate-800 text-xs";
        row.innerHTML = `
            <div class="flex items-center gap-1.5 w-24">
                <span class="text-slate-400 text-[11px]">Time:</span>
                <select class="routine-hour bg-slate-900 border border-slate-700 rounded px-1.5 py-1 text-slate-200" onchange="defaultRoutineItems[${idx}].hour = parseInt(this.value)">
                    ${Array.from({length: 24}, (_, i) => `<option value="${i}" ${i === item.hour ? 'selected' : ''}>${i.toString().padStart(2, '0')}:00</option>`).join('')}
                </select>
            </div>
            <div class="flex-1 min-w-[200px]">
                <input type="text" value="${item.activity}" class="w-full bg-slate-900 border border-slate-700 rounded px-2.5 py-1 text-slate-200" onchange="defaultRoutineItems[${idx}].activity = this.value">
            </div>
            <div class="flex items-center gap-1 w-24">
                <input type="number" value="${item.duration_minutes}" min="5" max="360" class="w-14 bg-slate-900 border border-slate-700 rounded px-1.5 py-1 text-slate-200 text-center" onchange="defaultRoutineItems[${idx}].duration_minutes = parseInt(this.value)">
                <span class="text-slate-400 text-[10px]">mins</span>
            </div>
            <div class="flex items-center gap-2">
                <label class="flex items-center gap-1 text-[11px] text-slate-300 cursor-pointer">
                    <input type="checkbox" ${item.is_outdoor ? 'checked' : ''} onchange="defaultRoutineItems[${idx}].is_outdoor = this.checked"> Outdoor
                </label>
                <select class="bg-slate-900 border border-slate-700 rounded px-1.5 py-1 text-[11px] text-slate-300" onchange="defaultRoutineItems[${idx}].commute_mode = this.value">
                    <option value="none" ${item.commute_mode === 'none' ? 'selected' : ''}>No Commute</option>
                    <option value="diesel_car_solo" ${item.commute_mode === 'diesel_car_solo' ? 'selected' : ''}>Solo Diesel</option>
                    <option value="petrol_car_solo" ${item.commute_mode === 'petrol_car_solo' ? 'selected' : ''}>Solo Petrol</option>
                    <option value="electric_metro" ${item.commute_mode === 'electric_metro' ? 'selected' : ''}>Metro</option>
                </select>
            </div>
        `;
        container.appendChild(row);
    });
}

function addCustomRoutineRow() {
    defaultRoutineItems.push({
        hour: 17,
        activity: "Evening Play / Park Walk",
        duration_minutes: 30,
        is_outdoor: true,
        commute_km: 0,
        commute_mode: "none"
    });
    renderRoutineInputs();
}

async function runRoutineOptimization() {
    try {
        const payload = {
            city_key: currentCityKey,
            routine: defaultRoutineItems
        };
        const res = await fetch("/api/optimize-routine", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
        const data = await res.json();

        // Update Summary Cards
        document.getElementById("routineResultsContainer").classList.remove("hidden");
        document.getElementById("resSavedDose").textContent = `${data.total_saved_dose_ug} µg`;
        document.getElementById("resSavedPercent").textContent = `${data.dose_reduction_percent}% Exposure Cut`;
        document.getElementById("resSavedCo2").textContent = `${data.co2_saved_kg} kg CO₂`;
        document.getElementById("resCigarettes").textContent = `${data.equivalent_cigarettes_avoided} Cigarettes`;
        document.getElementById("resShieldRating").textContent = data.overall_safety_rating;

        // Render Table
        const tbody = document.getElementById("routineOptimizedTableBody");
        tbody.innerHTML = "";

        data.routine_items.forEach(item => {
            const tr = document.createElement("tr");
            tr.className = "hover:bg-slate-900/50 transition";
            tr.innerHTML = `
                <td class="py-2.5 px-3 font-medium text-slate-200">${item.activity}</td>
                <td class="py-2.5 px-3 font-mono text-rose-400 line-through">${item.original_time}</td>
                <td class="py-2.5 px-3 font-mono font-bold text-emerald-400">${item.optimized_time}</td>
                <td class="py-2.5 px-3 text-slate-300 font-mono text-[11px]">${item.original_pm25} ➔ <b class="text-emerald-400">${item.optimized_pm25}</b></td>
                <td class="py-2.5 px-3 font-mono font-bold text-cyan-300">-${item.dose_saved_ug} µg</td>
                <td class="py-2.5 px-3">
                    <span class="inline-block px-2 py-0.5 rounded text-[10px] font-semibold bg-emerald-500/10 text-emerald-300 border border-emerald-500/30 mb-1">${item.action_badge}</span>
                    <p class="text-[11px] text-slate-400 leading-tight">${item.advice}</p>
                </td>
            `;
            tbody.appendChild(tr);
        });
    } catch (err) {
        console.error("Error optimizing routine:", err);
    }
}

// 4. IAQ & DIY Purifier Audit
async function runIaqAudit() {
    try {
        const payload = {
            room_name: document.getElementById("iaqRoomName").value,
            length_ft: parseFloat(document.getElementById("iaqLength").value),
            width_ft: parseFloat(document.getElementById("iaqWidth").value),
            has_ac: document.getElementById("iaqAc").checked,
            window_count: parseInt(document.getElementById("iaqWindows").value),
            cooking_source: document.getElementById("iaqCooking").value,
            carpet_present: document.getElementById("iaqCarpet").checked,
            plants_present: parseInt(document.getElementById("iaqPlants").value)
        };

        const res = await fetch("/api/iaq-audit", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
        const data = await res.json();

        document.getElementById("iaqRoomTitle").textContent = `${data.room_name}: IAQ Protection Blueprint`;
        document.getElementById("iaqScoreBadge").textContent = `IAQ Score: ${data.iaq_protection_score}/100`;
        document.getElementById("iaqCadrVal").textContent = `${data.specs.required_cadr_cfm} CFM`;

        // Vulnerabilities List
        const vulList = document.getElementById("iaqVulnerabilitiesList");
        vulList.innerHTML = "";
        data.vulnerabilities.forEach(v => {
            const li = document.createElement("li");
            li.textContent = v;
            vulList.appendChild(li);
        });

        // Actions List
        const actList = document.getElementById("iaqActionList");
        actList.innerHTML = "";
        data.action_plan.forEach(a => {
            const li = document.createElement("li");
            li.textContent = a;
            actList.appendChild(li);
        });

        // Specs & Cost
        document.getElementById("crCostSavings").textContent = `Saves ~₹${data.specs.cost_savings_inr.toLocaleString()} (${data.specs.savings_percentage}% vs Commercial)`;
        document.getElementById("crDiyCost").textContent = `₹${data.specs.estimated_diy_cost_inr.toLocaleString()}`;
        document.getElementById("crCommercialCost").textContent = `₹${data.specs.commercial_purifier_cost_inr.toLocaleString()}`;
        document.getElementById("crUnitsNeeded").textContent = `${data.specs.cr_boxes_needed} Unit (${data.specs.filters_needed} Filters)`;
        
        const plantGap = Math.max(0, data.recommended_plants_total - data.current_plants);
        document.getElementById("crPlantsGap").textContent = plantGap > 0 ? `Need ${plantGap} more plant(s)` : `Target Achieved (${data.current_plants})`;
    } catch (err) {
        console.error("Error in IAQ audit:", err);
    }
}

// 5. Direct Impact Simulator
async function updateSimulator() {
    const km = parseFloat(document.getElementById("simKm").value);
    const outdoorMins = parseInt(document.getElementById("simOutdoorMins").value);
    document.getElementById("simKmVal").textContent = `${km} km`;
    document.getElementById("simOutdoorMinsVal").textContent = `${outdoorMins} mins`;

    try {
        const payload = {
            city_key: currentCityKey,
            daily_commute_km: km,
            commute_mode_current: document.getElementById("simCurrentMode").value,
            commute_mode_alternative: document.getElementById("simAltMode").value,
            morning_outdoor_mins: outdoorMins,
            outdoor_mask: document.getElementById("simMask").value,
            home_purifier: document.getElementById("simPurifier").value,
            heating_source: document.getElementById("simHeating").value
        };

        const res = await fetch("/api/simulate-impact", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });
        const data = await res.json();

        document.getElementById("simTotalPmDose").textContent = data.total_pm_dose_saved_ug.toLocaleString();
        document.getElementById("simRiskCut").textContent = `Risk Cut ${data.health_hazard_risk_reduction_pct}%`;
        document.getElementById("simCo2Saved").textContent = `${data.total_co2_saved_kg} kg CO₂`;
        document.getElementById("simCigarettes").textContent = `${data.equivalent_cigarettes_avoided} Cigs`;
        document.getElementById("simNoxSaved").textContent = `${data.commute_nox_saved_g} g NOx`;

        // Update Biological text
        const maskLabel = document.getElementById("simMask").selectedOptions[0].text.split("(")[0];
        const purifierLabel = document.getElementById("simPurifier").selectedOptions[0].text.split("(")[0];
        document.getElementById("simBioText").textContent = 
            `By using ${maskLabel} during outdoor trips and running ${purifierLabel} at home, your lungs prevent ${data.total_pm_dose_saved_ug} µg of deep particulate entry. ` +
            `Replacing solo vehicle travel and biomass night heating prevents ${data.total_co2_saved_kg} kg of toxic greenhouse gases and soot daily.`;
    } catch (err) {
        console.error("Error updating simulator:", err);
    }
}

// 6. Vāyu Mitra AI Copilot
async function submitChatMessage() {
    const input = document.getElementById("chatInput");
    const msg = input.value.trim();
    if (!msg) return;

    input.value = "";
    appendChatMessage("user", msg);

    const submitBtn = document.getElementById("chatSubmitBtn");
    submitBtn.disabled = true;
    submitBtn.innerHTML = `<i data-lucide="loader" class="w-3.5 h-3.5 animate-spin"></i> Thinking...`;
    lucide.createIcons();

    try {
        const res = await fetch("/api/chat", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                message: msg,
                city_key: currentCityKey
            })
        });
        const data = await res.json();
        appendChatMessage("bot", data.reply, data.source);
    } catch (err) {
        appendChatMessage("bot", "Network connection hiccup. Please try again.");
    } finally {
        submitBtn.disabled = false;
        submitBtn.innerHTML = `<i data-lucide="send" class="w-3.5 h-3.5"></i> Ask AI`;
        lucide.createIcons();
    }
}

function sendQuickPrompt(promptText) {
    document.getElementById("chatInput").value = promptText;
    submitChatMessage();
}

function appendChatMessage(sender, text, source) {
    const history = document.getElementById("chatHistory");
    const div = document.createElement("div");
    div.className = "flex items-start gap-3";

    if (sender === "user") {
        div.innerHTML = `
            <div class="w-8 h-8 rounded-lg bg-slate-700 flex items-center justify-center shrink-0">
                <i data-lucide="user" class="w-4 h-4 text-slate-200"></i>
            </div>
            <div class="p-3 rounded-xl bg-slate-800 border border-slate-700 text-xs text-slate-200 max-w-2xl leading-relaxed">
                <p>${escapeHtml(text)}</p>
            </div>
        `;
    } else {
        // Simple markdown formatting
        const formatted = formatMarkdown(text);
        div.innerHTML = `
            <div class="w-8 h-8 rounded-lg bg-emerald-600 flex items-center justify-center shrink-0">
                <i data-lucide="bot" class="w-4 h-4 text-white"></i>
            </div>
            <div class="p-3.5 rounded-xl bg-slate-900 border border-slate-800 text-xs text-slate-200 max-w-2xl space-y-2 leading-relaxed">
                ${formatted}
                ${source ? `<span class="text-[9px] text-emerald-400/80 font-mono block pt-1 border-t border-slate-800">⚡ Engine: ${source}</span>` : ''}
            </div>
        `;
    }

    history.appendChild(div);
    history.scrollTop = history.scrollHeight;
    lucide.createIcons();
}

function clearChat() {
    const history = document.getElementById("chatHistory");
    history.innerHTML = `
        <div class="flex items-start gap-3">
            <div class="w-8 h-8 rounded-lg bg-emerald-600 flex items-center justify-center shrink-0">
                <i data-lucide="bot" class="w-4 h-4 text-white"></i>
            </div>
            <div class="p-3.5 rounded-xl bg-slate-900 border border-slate-800 text-xs text-slate-200 max-w-2xl space-y-2 leading-relaxed">
                <p class="font-bold text-emerald-400">Namaste! Chat reset. How may I assist your family today?</p>
            </div>
        </div>
    `;
    lucide.createIcons();
}

function escapeHtml(text) {
    const map = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#039;' };
    return text.replace(/[&<>"']/g, m => map[m]);
}

function formatMarkdown(text) {
    let html = escapeHtml(text);
    // Bold
    html = html.replace(/\*\*(.*?)\*\*/g, '<b>$1</b>');
    // Headers
    html = html.replace(/### (.*?)\n/g, '<h5 class="text-sm font-bold text-emerald-400 mt-2 mb-1">$1</h5>');
    // Bullet lists
    html = html.replace(/\n- (.*?)/g, '<div class="flex items-start gap-1.5 ml-2 mt-1"><span class="text-emerald-400">•</span><span>$1</span></div>');
    // Numbered lists
    html = html.replace(/\n(\d+)\. (.*?)/g, '<div class="flex items-start gap-1.5 ml-2 mt-1"><b class="text-cyan-400">$1.</b><span>$2</span></div>');
    // Paragraph breaks
    html = html.replace(/\n\n/g, '<div class="my-1.5"></div>');
    return html;
}

// 7. Community Ledger
async function loadCommunityData() {
    try {
        const res = await fetch("/api/community-ledger");
        const data = await res.json();

        document.getElementById("comFamilies").textContent = data.total_participating_families;
        document.getElementById("comPmAvoided").textContent = `${data.total_pm25_avoided_kg} kg`;
        document.getElementById("comCo2Saved").textContent = `${data.total_co2_saved_tons} Tons`;
        document.getElementById("comTrees").textContent = `${data.equivalent_trees_planted} Trees`;

        const list = document.getElementById("pledgesList");
        list.innerHTML = "";
        data.pledges.forEach(p => {
            const div = document.createElement("div");
            div.className = "p-3.5 rounded-xl bg-slate-950/70 border border-slate-800 text-xs space-y-1.5";
            div.innerHTML = `
                <div class="flex items-center justify-between">
                    <span class="font-bold text-slate-200">${p.community}</span>
                    <span class="px-2 py-0.5 rounded text-[10px] bg-emerald-500/20 text-emerald-300 font-mono">${p.status}</span>
                </div>
                <h6 class="font-semibold text-emerald-400">${p.initiative}</h6>
                <p class="text-slate-400 text-[11px]">${p.description}</p>
                <div class="flex items-center gap-3 pt-1 text-[10px] font-mono text-slate-400">
                    <span>👥 ${p.participants} Families</span>
                    <span>🌿 ${p.pm25_avoided_kg} kg PM2.5 Prevented</span>
                    <span>💨 ${p.co2_saved_kg} kg CO₂</span>
                </div>
            `;
            list.appendChild(div);
        });
    } catch (err) {
        console.error("Error loading community data:", err);
    }
}

// Citizen Violation Reporter
async function submitViolationReport() {
    const location = document.getElementById("vioLocation").value;
    const type = document.getElementById("vioType").value;
    const details = document.getElementById("vioDetails").value;

    try {
        const res = await fetch("/api/report-violation", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                location: location,
                incident_type: type,
                details: details
            })
        });
        const data = await res.json();

        document.getElementById("generatedNoticeCard").classList.remove("hidden");
        document.getElementById("generatedNoticeText").textContent = data.ai_drafted_notice;
        lucide.createIcons();
    } catch (err) {
        console.error("Error drafting violation report:", err);
    }
}

function copyNoticeText() {
    const text = document.getElementById("generatedNoticeText").textContent;
    navigator.clipboard.writeText(text);
    alert("Official Violation Notice copied to clipboard! Paste into Green Delhi App or Municipal grievance portal.");
}

function openPledgeModal() {
    const comm = prompt("Enter Your Apartment Society / Community Name:");
    if (!comm) return;
    const init = prompt("Enter Clean Air Initiative (e.g., 'EV Metro Feeder Shuttle'):", "Security Guard Radiant Electric Warmers");
    if (!init) return;

    fetch("/api/community-pledge", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
            community: comm,
            initiative: init,
            description: "Community pledge registered to mitigate winter smog and cut localized emissions.",
            participants: 75,
            pm25_avoided_kg: 8.5,
            co2_saved_kg: 320.0
        })
    }).then(() => {
        loadCommunityData();
        alert("Pledge successfully registered in Vāyu Community Ledger!");
    });
}
