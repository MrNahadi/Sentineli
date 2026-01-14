---
stepsCompleted: [1, 2]
inputDocuments:
  - problem-solution-2026-01-12.md
  - challenge.md
date: 2026-01-12
author: Nahadi
---

# Product Brief: GDG-Datathon

## Executive Summary

**Agri-Nexa** is an AI-driven agricultural intelligence platform that bridges the data chasm between satellite science and smallholder farmers in Kenya. By combining **climate risk monitoring** with **market intelligence** in a single system, we transform invisible satellite data into visible, actionable SMS alerts - giving rain-fed farmers data visibility they've never had.

The platform uses LightGBM models to detect environmental anomalies (drought/flood) and predict market dynamics, with SHAP-powered explainability ensuring farmers understand *why* they receive each alert. When conditions breach critical thresholds, the system can trigger parametric insurance payouts via MPESA within 24 hours - eliminating the costly manual verification that makes traditional insurance unaffordable.

**Target:** 500+ smallholder farmers in Nakuru, Nyandarua, Narok, and Kajiado counties.

---

## Core Vision

### Problem Statement

Rain-fed smallholder farmers in Kenya make high-stakes decisions - when to plant, when to harvest, when to sell - essentially blind. Traditional knowledge fails as climate patterns shift. When crops fail, insurance claims take months of manual verification, arriving too late to prevent financial ruin.

**The core failure is timing and data visibility, not farming skill.**

### Problem Impact

- **70%** of Kenyan farmers are smallholders dependent on rain-fed agriculture
- Drought/flood events can wipe out an entire season's income in days
- Post-harvest losses from poor market timing reach **30-40%** of value
- Women and youth farmers are disproportionately affected due to information access gaps

### Why Existing Solutions Fall Short

| Current Approach | Gap |
|-----------------|-----|
| **Traditional Insurance** | Manual verification costs exceed payout value for small farms |
| **Weather Apps** | Require smartphones, data, English literacy |
| **Extension Officers** | Can't reach every farm at critical decision windows |
| **Market Information Systems** | Reactive, not predictive; don't connect to risk |

**No solution currently bridges satellite intelligence to SMS delivery while connecting risk protection to market optimization.**

### Proposed Solution

**Agri-Nexa: A Resilience Ecosystem**

1. **Phase 1 (Planting):** "Prophet" module advises optimal planting windows based on seasonal forecasts
2. **Phase 2 (Growing):** "Shield" module monitors for climate shocks → automatic payout triggers  
3. **Phase 3 (Harvest):** "Prophet" advises optimal selling timing based on regional supply predictions

**Digital Core, Analog Edge:** All AI processing in the cloud; all value delivered via basic SMS/USSD.

### Key Differentiators

| Differentiator | Why It Matters |
|---------------|----------------|
| **Hybrid Intelligence** | Single satellite analysis powers both risk AND market decisions |
| **Explainable AI (SHAP)** | Farmers see reasoning behind every alert - builds trust |
| **SMS-First Architecture** | Works on any phone, any network, any literacy level |
| **Parametric Speed** | 24-hour payout vs 3-month traditional claims |
## Target Users

### Primary Users

#### 1. Mama Wanjiku (The Vulnerable Smallholder)
*   **Profile:** 45-year-old widow in Nakuru, farming 2 acres of maize/beans to pay school fees.
*   **Tech Access:** Basic feature phone (USSD/SMS only), illiterate in English, trusts local radio/church.
*   **Core Need:** **Survival & Safety.** She cannot afford to lose a crop. She needs protection she can trust without paperwork.
*   **Agri-Nexa Interaction:**
    *   **Passive:** Receives a Voice Alert (in Kikuyu) warning of a 2-week dry spell.
    *   **Benefit:** Receives an automatic 4,000 KES MPESA payout when the satellite detects crop failure, allowing her to buy food without selling her cow.

#### 2. Kipchoge (The Young Agropreneur)
*   **Profile:** 24-year-old in Nyandarua, leasing 1 acre for high-value vegetables (potatoes/cabbages).
*   **Tech Access:** Entry-level Android smartphone, limited data bundles, active on WhatsApp.
*   **Core Need:** **Profit Maximization.** He treats farming as a business and hates selling at a loss due to market gluts.
*   **Agri-Nexa Interaction:**
    *   **Active:** "Pulls" market data via USSD/SMS: *"Predict potato price Nakuru market next Sat?"*
    *   **Benefit:** Agri-Nexa advises him to hold harvest for 5 days or sell in a different market for 30% higher profit.

### Secondary Users

#### 3. Mr. Omondi (The Cooperative Chairman)
*   **Profile:** Leader of a 200-member Farmers' Co-op. Responsible for aggregate marketing and issuing input loans.
*   **Core Need:** **Risk Mitigation.** If members' crops fail, they default on loans, bankrupting the co-op.
*   **Agri-Nexa Interaction:** Uses the **Web Dashboard** to monitor regional risk and bulk-enroll members in "Climate Shield" insurance.

### User Journey (Mama Wanjiku's "Shield" Experience)

1.  **Registration:** At the Co-op meeting, Mr. Omondi helps her register via USSD `*123#`.
2.  **Monitoring (Invisible):** Satellites track her farm's rainfall and soil moisture for 2 months. She does nothing.
3.  **The Event:** A severe 21-day drought hits during the flowering stage (critical window).
4.  **The Trigger:** LightGBM model detects the anomaly -> Triggers Payout.
5.  **The Notification:** Mama Wanjiku gets a Voice Call: *"Agri-Nexa has detected drought on your farm. Insurance payout approved."*
6.  **The Outcome:** **MPESA Alert:** *Confirmed. You have received KES 4,500 from Agri-Nexa.* She buys maize flour immediately.

## Success Metrics

### North Star Metric
*   **Resilience Ratio:** The percentage of registered farmers who recover from a climate shock *without* selling productive assets (livestock/land) or withdrawing children from school.

### User Success Metrics (Value Creation)
*   **Financial Safety:** 100% of "Trigger Events" result in a payout disbursement within **24 hours** (vs. 3-6 months for traditional insurance).
*   **Market Optimization:** Farmers gain **>20% revenue increase** by using "Prophet" alerts to time their sales (avoiding market gluts).
*   **Trust & Retention:** >75% of pilot users renew their "Climate Shield" subscription for the second season.

### Technical Performance KPIs (Hackathon Validation)
*   **Model Precision:** LightGBM model achieves **>85% F1-Score** on historical back-testing (correctly identifying past drought years vs. normal years).
*   **System Latency:** < 5 minutes from "Satellite Data Ingestion" to "SMS Alert Generation."
*   **Localization Coverage:** 100% of generated alerts are successfully translated into Swahili and Kikuyu/Kalenjin by the GenAI module.

### Business & Impact Objectives
1.  **Inclusivity Target:** >40% of registered users are women.
2.  **Cost Efficiency:** Transaction cost per policy < $0.50 USD (enabling micro-insurance viability).
3.  **Scale Potential:** Architecture capable of handling **10,000 concurrent triggers** (simulating a regional drought).

## MVP Scope

### Core Features (Must-Have for Demo)

#### 1. The "Climate Shield" Engine (Backend)
*   **Data Pipeline:** Automated ingestion of CHIRPS (Rainfall) and Sentinel-2 (NDVI) for Nakuru County.
*   **Risk Model:** LightGBM classifier trained on 2020-2024 historical data to detect drought anomalies.
*   **Trigger System:** Logic engine that executes `If Anomaly > Threshold THEN Payout`.

#### 2. The "Transparency" Dashboard (Web UI)
*   **Interactive Map:** Visualizes risk levels across Nakuru (Green/Yellow/Red zones).
*   **Farmer Registry:** Mock database of 50 farmers with profiles (Crop, Location, Phone).
*   **Live Console:** A log window showing system actions: *"Processing Satellite Data... Anomaly Detected... Triggering Payout..."*

#### 3. Communication Simulation (The "Analog Edge")
*   **SMS/USSD Mock:** A UI component simulating the farmer's phone screen.
*   **Alert Generation:** GenAI (Gemini) generating the text: *"Mama Wanjiku, drought detected. payout of KES 4,000 sent."*

### Out of Scope for MVP
*   **Real-time Satellite Feeds:** We will use *historical data* replayed as if it were live (to guarantee we find a "drought" during the demo).
*   **Live Money Payments:** We will use MPESA sandbox or just log the transaction success.
*   **Complex Market Prediction:** The "Market Prophet" will use static historical price rules rather than a live predictive ML model for this version.
*   **Native Mobile Apps:** Web dashboard + SMS simulation only.

### MVP Success Criteria (The "It Works" Checklist)
1.  **End-to-End Flow:** Can we start the "Simulation," identify a drought, and see the SMS arrive (simulated) without crashing?
2.  **Explainability:** Does clicking a "Trigger" on the dashboard show *exactly* why it fired (e.g., "Rainfall -40%")?
3.  **Visual Impact:** Does the map look cool and understandable to a layperson judge?

### Future Vision (Post-Hackathon)
*   **Phase 2:** Full MPESA Integration & USSD Menu for "Market Prophet" active queries.
*   **Phase 3:** "Trust Network" - Integration with local Cooperative ERP systems for auto-deduction of premiums.
*   **Phase 4:** Expansion to Pastoralists (Livestock Insurance) using similar logic.

