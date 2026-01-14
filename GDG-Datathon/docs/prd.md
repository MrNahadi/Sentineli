---
stepsCompleted:
  - step-01-init
  - step-02-discovery
  - step-03-success
  - step-04-journeys
  - step-05-domain
  - step-06-innovation
  - step-07-project-type
  - step-08-scoping
  - step-09-functional
  - step-10-nonfunctional
  - step-11-polish
classification:
  projectType: SaaS Platform / Web Application
  domain: Agritech / Insuretech
  complexity: High
  projectContext: greenfield
inputDocuments:
  - _bmad-output/planning-artifacts/product-brief-GDG-Datathon-2026-01-12.md
  - _bmad-output/problem-solution-2026-01-12.md
  - challenge.md
workflowType: 'prd'
---

# Product Requirements Document - Agri-Nexa

**Author:** Nahadi  
**Date:** 2026-01-12  
**Project:** GDG-Datathon (AI4SU Challenge)

---

## Product Vision & Strategy

**Agri-Nexa** is an AI-driven "Resilience Ecosystem" bridging the data chasm between satellite science and smallholder farmers in Kenya. It transforms invisible satellite data into actionable SMS alerts and automatic financial safety nets.

### The Core Problem
Rain-fed smallholder farmers (70% of Kenya's agriculture) face a "Vulnerability Gap". They lack timely weather/market intelligence to optimize planting, and traditional insurance is too slow (months to verify) to save them from climate shocks.

### The Solution: "Prophet + Shield"
Agri-Nexa combines two traditionally separate domains into a single "Hybrid Intelligence" platform:
1.  **The Shield (Risk):** Uses LightGBM + Satellite Data (CHIRPS/Sentinel-2) to detect drought anomalies and trigger **Parametric Insurance payouts** instantly via MPESA.
2.  **The Prophet (Market):** Uses the same data to predict market supply gluts, advising farmers via SMS/USSD on the optimal window to sell.

**Strategic Innovation:**
*   **Invisible Insurance:** Removing the "Claims Process" entirely.
*   **Generative Localization:** Using LLMs (Gemini) as a rigid translation layer to convert data into vernacular (Kikuyu/Swahili) voice/text.
*   **Simulation MVP:** For the Hackathon, we are building a "Transparent Simulation" to prove the technical feasibility without legal/regulatory constraints.

---

## Success Criteria

### User Success (The "Why")
*   **Financial Safety:** 100% of detected "Trigger Events" result in a payout disbursement simulation within **24 hours** (vs. 3-6 months traditional).
*   **Market Optimization:** Farmers gain **>20% imputed revenue increase** by following "Prophet" sales timing advice.
*   **Resilience Ratio (North Star):** Zero asset liquidation (selling cows/land) required to survive a drought season.

### Business & Technical Success (The "How")
*   **Model Precision:** LightGBM model achieves **>85% F1-Score** on historical back-testing (2020-2024 data).
*   **System Latency:** < 5 minutes from "Satellite Data Ingestion" to "SMS Alert Generation".
*   **Inclusivity:** Support for **3 languages** (English, Swahili, Kikuyu) via Text and Voice.
*   **Cost Efficiency:** Transaction cost per policy < $0.50 USD (enabling micro-insurance viability).

---

## Product Scope & Phased Development

### MVP Strategy: "The Transparent Simulation"
Since we cannot legally dispense insurance or integrate live MPESA money during a hackathon, the MVP focus is on **Technical Proof of Concept** + **User Experience Simulation**. We will "Show, don't just tell" by processing actual satellite data to trigger simulated payouts.

### MVP Feature Set (Phase 1 - Hackathon Deliverable)
**Core User Journeys:**
1.  **Mama Wanjiku (Passive):** Receives SMS triggered by satellite anomaly.
2.  **Mr. Omondi (Admin):** Visualizes the risk map and sees the trigger event log.

**Must-Have Capabilities:**
*   **Data Ingestion:** Pipeline for CHIRPS/Sentinel-2 data (Nakuru County, Past 5 years).
*   **Risk Engine:** LightGBM model scoring "Drought Risk" (0-1).
*   **Trigger Logic:** `If Risk > 0.8 Then Payout`.
*   **Simulation Dashboard:** Web UI showing the map, notional farmer registry, and "Live Event Log".
*   **Communication Mock:** UI component displaying "Sent SMS: [Content]" validation.

### Future Roadmap
*   **Phase 2 (Pilot Readiness):** Live Data Pipelines (Airflow), Real MPESA B2C Integration, IRA Sandbox deployment.
*   **Phase 3 (Expansion):** Market Prophet ML Module, Pastoralist (Livestock) Support, Co-op ERP Integration.

---

## User Journeys

### 1. Mama Wanjiku: The "Climate Shield" Experience (Passive/Survival)
*   **Persona:** 45-year-old widow, 2 acres maize, feature phone, illiterate in English.
*   **Scene:** Rains stop mid-season. Anxiety builds uniquely in the village.
*   **Action:** Phone rings. A voice in **Kikuyu** says: *"Mama Wanjiku, Agri-Nexa detected a dry spell. Insurance is active."*
*   **Resolution:** 3 days later, SMS/MPESA alert: *"Confirmed. Received KES 4,500."* She buys food for the family.
*   **Key Requirement:** Voice Call/TTS Capability, Passive Monitoring.

### 2. Kipchoge: The "Market Prophet" Strategy (Active/Profit)
*   **Persona:** 24-year-old agropreneur, 1 acre potatoes, smartphone.
*   **Scene:** Harvest week. Broker offers low price. Kipchoge needs data.
*   **Action:** Dials `*384*99#`. Selects "Market Prices". SMS Reply: *"Nakuru: 1,600 (Flat). Narok: 2,200 (Rising). Hold 3 days."*
*   **Resolution:** Sells in Narok for 30% profit.
*   **Key Requirement:** USSD Menu Builder, "Pull" Query Logic.

### 3. Mr. Omondi: The "Guardian" Dashboard (Admin/Ops)
*   **Persona:** Co-op Chairman, Laptop user.
*   **Scene:** Regional drought alarm raised. Members panicking.
*   **Action:** Logs into Web Portal. Sees "Risk Map" glowing red. Filters by location. Clicks "Trigger History" to see *Cause: Rainfall < 30mm*.
*   **Resolution:** Prints beneficiary list. Trust in Co-op increases.
*   **Key Requirement:** Geospatial Visualization, Audit Logs.

---

## Functional Requirements

### Risk Intelligence Engine (Backend)
*   **FR1:** The System can ingest historical CHIRPS rainfall data (GeoTIFF) and Sentinel-2 NDVI data for a specified date range and bounding box.
*   **FR2:** The System can calculate a "Drought Risk Score" (0.0 - 1.0) for a specific geolocation using a pre-trained LightGBM model.
*   **FR3:** The System can determine if a Risk Score exceeds the redefined "Payout Threshold".
*   **FR4:** The System can generate SHAP values (feature importance) explaining the primary drivers of a specific Risk Score.

### Farmer Interaction (USSD/SMS Simulation)
*   **FR5:** The System can simulate sending an SMS notification to a specific farmer phone number.
*   **FR6:** The System can generate localized alert text in English, Swahili, and Kikuyu using a GenAI translation layer.
*   **FR7:** Farmers can query their current insurance status via a simulated USSD menu.
*   **FR8:** Farmers can query current market prices for specific crops via a simulated USSD menu.

### Admin Management (Web Dashboard)
*   **FR9:** Admins can visualize "Risk Zones" on an interactive map of Nakuru County.
*   **FR10:** Admins can view a list of enrolled farmers with their profile data (Location, Crop, Phone) and filter by "Risk Status".
*   **FR11:** Admins can view the detailed "Trigger History" for any specific farmer (Audit Log).
*   **FR12:** Admins can view the SHAP explanation graph for any specific trigger event.

### Payout Engine (Transaction Simulation)
*   **FR13:** The System can automatically trigger a "Payout Event" when a farmer's Risk Score exceeds the threshold.
*   **FR14:** The System can calculate the specific payout amount based on the farmer's policy tier and log a successful "MPESA Transaction" (Mock).
*   **FR15:** The System can prevent duplicate payouts for the same drought event ID.

---

## Technical Architecture & Compliance

### Non-Functional Requirements (Quality Attributes)
*   **Performance:** Trigger calculation for 50k farms within **30 minutes** of data ingestion. Dashboard renders map within **3 seconds** on 3G.
*   **Reliability:** USSD Gateway 99.9% uptime. Payout transactions must be atomic (All or Nothing).
*   **Accessibility:** Support for Feature Phones (no internet) and Vernacular Languages (Swahili/Kikuyu).
*   **Security:** Farmer PII (National ID) hashed in DB. Immutable Audit Logs for financial triggers.

### Architecture & Constraints
*   **Project Type:** B2B2C SaaS Platform (Multi-tenant for Co-ops).
*   **Geospatial Processing:** Backend must handle raster data efficiently.
*   **Offline-First:** Farmer interface assumes zero internet connectivity.
*   **Integration:** 
    *   **MPESA B2C:** Async callback handling.
    *   **Africa's Talking:** Webhook listener for SMS/USSD.
    *   **Sentinel Hub:** Python Client API.

### Technology Stack
*   **Core Backend:** Python (FastAPI) - Asynchronous API handling & ML orchestration.
*   **Frontend (Admin):** React.js + Leaflet - Interactive geospatial dashboard.
*   **Mobile (Farmer):** USSD & SMS (Africa's Talking API) - Zero-internet interface.
*   **Database:** PostgreSQL + PostGIS - Geospatial data storage.
*   **AI & ML:** 
    *   **Predictive:** LightGBM (Risk Scoring), SHAP (Explainability).
    *   **Generative:** Google Gemini (Vernacular Translation & Contextualization).
*   **Infrastructure:** Docker containers, GitHub Actions (CI/CD).

### Domain Compliance
*   **Insurance Sandbox:** System design must align with IRA Sandbox framework (auditability).
*   **Data Sovereignty:** Compliance with Kenya Data Protection Act (2019).
*   **Explanation (XAI):** "Black Box" decisions prohibited for financial payouts; SHAP explanations required.
