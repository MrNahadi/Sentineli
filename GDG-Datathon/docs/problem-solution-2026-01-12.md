# Problem Solving: AI-Driven Agricultural Intelligence Platform
**Date:** 2026-01-12
**Facilitator:** CIS Problem Solving Workflow

## 1. Problem Definition

### Initial Problem Description
Smallholder farmers in Africa (specifically Kenya) rely on rain-fed agriculture and are highly vulnerable to climate shocks like irregular rainfall, droughts, and flash floods. They face significant information gaps leading to poor planting decisions and post-harvest losses. Furthermore, they suffer from financial exclusion because traditional insurance is too slow and expensive, leaving them without a safety net when crops fail.

### Problem Context
- **Location:** Kenya (Focus counties: Nakuru, Nyandarua, Narok, Kajiado).
- **Stakeholders:**
    - Primary: Rain-fed smallholder farmers (Maize/Vegetables).
    - Secondary: Cooperative Leaders, Extension Officers.
- **Triggers:** Climate anomalies (droughts/floods), lack of data, manual insurance assessment processes.
- **Impact:** Livelihood instability, food insecurity, financial ruin for farmers, inefficient resource allocation.

### Refined Problem Statement
**The Vulnerability Gap:** Rain-fed smallholder farmers in Kenya currently lack timely, actionable climate and market intelligence and access to affordable, responsive financial protection. This "blind spot" forces them to make high-stakes planting decisions without data and leaves them financially exposed to climate shocks due to the slowness and cost of traditional manual insurance models.

**The "How Might We":** How might we use geospatial data and AI to help farmers anticipate, plan, and adapt by providing predictive insights and rapid compensation mechanisms?

### Success Criteria
A successful solution must:
1.  **Provide Actionable Intelligence:** Deliver early warnings (weather) or market forecasts to farmers.
2.  **Enable Financial Safety:** Facilitate rapid, data-driven insurance payouts (parametric triggers) or optimized market timing.
3.  **Ensure Inclusivity:** Be accessible to women, youth, and users with low connectivity/literacy (local languages, voice).
4.  **Target Specific Region:** Effectively cover Nakuru, Nyandarua, Narok, and Kajiado counties.
5.  **Be Explainable:** Logic for triggers/insights must be transparent to users.

## 2. Problem Diagnosis and Bounding

### Is/Is Not Analysis

We use this analysis to strictly define the boundaries of the problem space, ensuring our solution targets the specific "gap" identified.

| Dimension | IS (The Problem Space) | IS NOT (Out of Scope/Comparison) | Distinction/Insight |
| :--- | :--- | :--- | :--- |
| **Who** | **Rain-fed Smallholder Farmers** in Kenya (Maize/Veg). <br> Cooperatives & Extension Officers. <br> Women & Youth focus. | Large-scale commercial farms with irrigation. <br> Urban populations. | Users are highly vulnerable, resource-constrained, and rely on *nature* (rainfall) rather than infrastructure. |
| **Where** | **Specific Counties:** Nakuru, Nyandarua, Narok, Kajiado. <br> **Conditions:** Low-bandwidth/offline areas. | Integrated/Irrigated agricultural zones. <br> High-connectivity urban centers. | Solution must be "lightweight" and localized. Cannot rely on high-speed internet. |
| **What** | **Information & Financial Gap:** Lack of timely weather/market data. <br> Slow/Manual insurance claims. | A lack of farming skill/knowledge (farmers know *how* to farm, just not *when*). <br> General banking/lending issues. | The core failure is *timing* and *data visibility*, not the farming activity itself. |
| **When** | **Critical Windows:** Planting decisions, Harvest timing, Extreme weather events (shocks). | Stable periods. <br> Long-term policy planning horizons (decades). | value is highest in *real-time* or *short-term predictive* windows essential for immediate decision making. |

### Emerging Patterns
1.  **Time Sensitivity:** The problem is acute because decisions (planting/selling) or relief (insurance payout) happen too slowly relative to the environment (weather shocks).
2.  **Infrastructure Constraint:** The profound lack of connectivity and literacy dictates the *form* the solution must take (SMS/Voice/Offline-first).
3.  **Nature Dependency:** The reliance on *rain-fed* agriculture means Environmental anomalies are the primary antagonist.

## 3. Root Cause Analysis

We apply **Systems Thinking** to understand the feedback loops maintaining this vulnerability.

### System Dynamics Mapping

#### 1. The Data Blindness Loop (Farmer Side)
*   **Symptom:** Planting at suboptimal times leading to yield loss.
*   **Why?** Reliance on traditional knowledge which is failing due to Climate Change.
*   **Why?** Lack of localized, scientific weather forecasts.
*   **Why?** Weather stations are sparse; satellite data is inaccessible/complex.
*   **Root Cause:** **Inaccessibility of Micro-Climate Intelligence.** The data exists (satellites) but isn't bridged to the user's context (farm level).

#### 2. The Insurance Cost Loop (Provider Side)
*   **Symptom:** Insurance is too expensive or unavailable.
*   **Why?** "Verification Costs" are high (sending an agent to check a dead crop cost more than the payout).
*   **Why?** Reliance on manual verification of claims.
*   **Why?** Lack of trusted, automated "Truth Source" to trigger payouts.
*   **Root Cause:** **High Transaction Friction.** The cost of verifying "truth" manually makes low-value policies unviable.

### Summary of Root Causes
1.  **The Bridge-less Data Chasm:** High-level scientific data (Satellite) is not translated into low-level actionable directives (SMS/Voice).
2.  **The "Cost of Truth" Barrier:** Manual verification makes financial safety nets economically impossible for small amounts.

## 4. Force Field Analysis & Strategy

### Force Field Analysis
**Driving Forces (Propellers):**
*   **Mobile Money Ecosystem:** Kenya's MPESA dominance means "payouts" can be instant and digital, solving the distribution problem.
*   **Open Data Revolution:** Access to Sentinel-2, ERA5, and CHIRPS data is free and high-quality.
*   **Desperation for Stability:** Users are actively seeking solutions, reducing customer acquisition friction if trust is established.

**Restraining Forces (Anchors):**
*   **The Connectivity Gap:** Users cannot download large apps or maintain data connections.
*   **The "Black Box" Trust Issue:** Farmers may not trust a satellite they can't see to judge their farm.
*   **Complexity:** Agricultural science is complex; explaining *why* a payout failed via SMS is hard.

### Strategic Pivots
1.  **Digital Core, Analog Edge:** Perform 100% of the heavy lifting (AI/Processing) on the cloud; deliver 100% of the value via low-tech rails (SMS/USSD/Voice).
2.  **Trust via Intermediaries:** Empower the "Secondary Users" (Extension Officers/Co-ops) with the rich visualization tools so they can explain/validate the system to farmers.

## 5. Solution Ideation

We generated concepts focusing on the two tracks (Risk vs. Market) and a hybrid approach.

### Concept 1: "The Climate Shield" (Track 1 Focus)
*   **Core Metaphor:** An automated umbrella that opens *before* you get wet.
*   **Mechanism:** A pure **Parametric Insurance** engine.
*   **Workflow:**
    1.  AI monitors 10-day rolling rainfall (CHIRPS) and Soil Moisture (Sentinel).
    2.  If moisture drops below `Threshold X` during `Growth Stage Y` -> **TRIGGER**.
    3.  System automatically disburses micro-payout via MPESA to registered farmers in that geolocation.
*   **Pros:** Instant relief, zero claims processing cost.
*   **Cons:** "Basis Risk" (Farmer suffers but model says fine); requires insurance partner.

### Concept 2: "The Market Prophet" (Track 2 Focus)
*   **Core Metaphor:** A financial advisor in your pocket.
*   **Mechanism:** **Yield & Price Forecasting** engine.
*   **Workflow:**
    1.  AI analyzes regional crop health (NDVI) to predict oversupply (Market Glut) or shortage.
    2.  System sends SMS: "Maize prices in Nakuru expected to drop. Sell now or move to Narok Market."
    3.  Suggests optimal harvest window based on weather forecast.
*   **Pros:** Increases income directly; less regulatory red tape than insurance.
*   **Cons:** Doesn't protect against total crop failure.

### Concept 3: "Agri-Nexa Hybrid" (Integrated)
*   **Core Metaphor:** A resilience ecosystem.
*   **Mechanism:** Uses the *same* satellite analysis to drive both decisions.
*   **Workflow:**
    1.  **Phase 1 (Planting):** "Prophet" advises *what* to plant based on seasonal forecast.
    2.  **Phase 2 (Growing):** "Shield" monitors for shocks. If drought hits -> Payout.
    3.  **Phase 3 (Harvest):** "Prophet" advises *when* to sell residue yield.
*   **Innovation:** The insurance premium is paid/subsidized by the Cooperative using the increased profits from the Market Intelligence.

## 6. Solution Evaluation

| Criteria | Climate Shield (Track 1) | Market Prophet (Track 2) | Agri-Nexa (Hybrid) |
| :--- | :--- | :--- | :--- |
| **User Impact** | High (Survival) | Medium (Profit) | **Very High** (Resilience) |
| **Feasibility** | Medium (Complex Regs) | High (Data Only) | Low (Complex Build) |
| **Trust Factor** | Low (Basis Risk) | Medium (Accuracy?) | **High** (Constant Utility) |
| **Technical Load**| Heavy (Data) | Heavy (Data) | **Very Heavy** |

**Selection:** **Agri-Nexa Hybrid**
**Rationale:** While technically more demanding, the Hybrid model solves the "Trust" issue. By providing daily market/weather value (Prophet), we earn the farmer's trust. This trust is the currency required to sell the "invisible" protection of parametric insurance (Shield). It creates a self-reinforcing loop of utility and safety.

## 7. Implementation Plan (MVP)

### Phases
1.  **Phase 1: The "Digital Twin" Infrastructure**
    *   Ingest Sentinel-2 (NDVI), CHIRPS (Rain), and ERA5 (Temp) data for the target counties.
    *   Build the Geospatial Database (PostGIS/BigQuery).
    *   Train the basic "Normal vs Anomaly" detection model.
2.  **Phase 2: The SMS/Voice Gateway**
    *   Integrate with Africa's Talking or Twilio API.
    *   Develop the "Translator Engine": Converts `NDVI < 0.3` -> "Warning: Dry spell detected. Conserve moisture."
    *   Pilot with 50 Cooperative Leaders (Secondary Users).
3.  **Phase 3: The Payout Prototype**
    *   Simulate payout triggers (Ghost Mode) on historical data to tune sensitivity.
    *   Partner with a local insurer sandbox for regulatory compliance.

### Architecture Overview

#### Tech Stack
| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Front-end** | React + Vite + TailwindCSS | Fast, modern dashboard for Co-op Leaders & Extension Officers |
| **Back-end** | Python (FastAPI) | High-performance async API for data processing & business logic |
| **ML/AI** | LightGBM | Gradient boosting for anomaly detection & yield prediction (fast, low-memory) |
| **Explainability** | SHAP | Feature importance explanations ("Why was this triggered?") |
| **GenAI** | Gemini 2.5 | Natural language alert generation & multi-language translation (Swahili, Kalenjin, etc.) |
| **Infrastructure** | Docker | Containerized deployment for reproducibility & scaling |

#### System Architecture
```
┌─────────────────────────────────────────────────────────────────────┐
│                        DATA INGESTION LAYER                         │
│  Sentinel-2 (NDVI) │ CHIRPS (Rainfall) │ ERA5 (Temperature/Soil)    │
└──────────────────────────────┬──────────────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                     INTELLIGENCE LAYER (Docker)                     │
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐  │
│  │   LightGBM      │    │     SHAP        │    │   Gemini 2.5    │  │
│  │ Anomaly/Yield   │───▶│  Explainability │───▶│ Language Gen    │  │
│  │   Prediction    │    │   Engine        │    │ (Swahili/etc)   │  │
│  └─────────────────┘    └─────────────────┘    └─────────────────┘  │
└──────────────────────────────┬──────────────────────────────────────┘
                               ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      API LAYER (FastAPI + Docker)                   │
│  /api/alerts │ /api/triggers │ /api/dashboard │ /api/farmers        │
└──────────────────────────────┬──────────────────────────────────────┘
                               ▼
┌───────────────────────────────┬─────────────────────────────────────┐
│      DELIVERY LAYER           │         USER LAYER                  │
│  ┌─────────────────────┐      │  ┌─────────────────────────────┐    │
│  │ SMS/USSD Gateway    │──────│─▶│ Feature Phone (Farmer)      │    │
│  │ (Africa's Talking)  │      │  └─────────────────────────────┘    │
│  └─────────────────────┘      │  ┌─────────────────────────────┐    │
│  ┌─────────────────────┐      │  │ React Dashboard (Co-op/Ext) │    │
│  │ React + Vite + TW   │──────│─▶│ Risk Maps, Trigger Logs     │    │
│  └─────────────────────┘      │  └─────────────────────────────┘    │
└───────────────────────────────┴─────────────────────────────────────┘
```

#### Key Technical Decisions
1.  **LightGBM over Deep Learning:** Faster training, lower memory footprint, excellent for tabular geospatial features. Ideal for hackathon timeline.
2.  **SHAP for Trust:** Directly addresses the "Black Box" restraining force. Can generate explanations like: "Payout triggered because: Rainfall (-40% below normal) + Soil Moisture (Critical) + Growth Stage (Flowering)."
3.  **Gemini 2.5 for Localization:** Translates technical alerts into natural Swahili/Kalenjin, and can power a Voice Bot for illiterate users.
4.  **FastAPI + Docker:** Async performance for concurrent requests; containerized for easy deployment to any cloud (GCP/AWS/Azure).

## 8. Risk Management

| Risk | Impact | Mitigation Strategy |
| :--- | :--- | :--- |
| **Basis Risk** (Model is wrong) | Critical | **Hybrid Validation:** Require confirmation from the local "Co-op Leader" via USSD to validate the satellite trigger before payout. |
| **SMS Cost** | Medium | **Batching:** Send grouped alerts (weekly) rather than daily, unless critical. Use USSD for "pull" requests. |
| **Data Gaps** | High | **Interpolation:** Use ERA5 reanalysis data to fill gaps where satellite coverage is cloudy. |

## 9. Success Metric

1.  **Adoption:** 500+ Farmers registered in pilot counties.
2.  **Accuracy:** >85% correlation between "Trigger Alerts" and actual ground reports.
3.  **Speed:** Payout/Alert generation < 24 hours of event detection.
4.  **Inclusivity:** >40% of users are women; >50% usage in local language (not English).

## 10. Data Sources & Datasets

### 10.1 Satellite Imagery & Vegetation Indices

| Dataset | Source | Resolution | Use Case | Access |
| :--- | :--- | :--- | :--- | :--- |
| **Sentinel-2** | ESA / Google Earth Engine / AWS | 10m | NDVI, crop health monitoring, land cover | [GEE Catalog](https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR) |
| **MODIS NDVI** (MOD13A2/MYD13A2) | NASA / GEE | 250m-1km | Regional vegetation monitoring, 16-day composites | [GEE Catalog](https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MOD13A2) |
| **Digital Earth Africa Sentinel-2** | AWS Open Data | 10m | Africa-specific, cloud-optimized (COGs) | [AWS Registry](https://registry.opendata.aws/deafrica-sentinel-2/) |
| **Landsat Collection 2** | USGS / GEE | 30m | Long-term historical analysis (1984-present) | [GEE Catalog](https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC08_C02_T1_L2) |

### 10.2 Rainfall & Precipitation Data

| Dataset | Source | Resolution | Coverage | Access |
| :--- | :--- | :--- | :--- | :--- |
| **CHIRPS v2/v3** | CHC-UCSB | 0.05° (~5km) | 1981-present, Africa focus | [CHIRPS Data](https://data.chc.ucsb.edu/products/CHIRPS-2.0/) |
| **Digital Earth Africa CHIRPS** | AWS | 5km | Daily/monthly, Africa | [AWS Registry](https://registry.opendata.aws/deafrica-chirps/) |
| **GPM IMERG** | NASA | 0.1° (~10km) | Near real-time precipitation | [GEE: NASA/GPM_L3/IMERG_V07](https://developers.google.com/earth-engine/datasets/catalog/NASA_GPM_L3_IMERG_V07) |
| **TAMSAT** | University of Reading | 4km | Africa-specific rainfall estimates | [TAMSAT](https://www.tamsat.org.uk/) |

### 10.3 Climate & Weather Reanalysis

| Dataset | Source | Resolution | Variables | Access |
| :--- | :--- | :--- | :--- | :--- |
| **ERA5-Land** | Copernicus/ECMWF | 9km (~0.1°) | Temperature, soil moisture, evapotranspiration | [Copernicus CDS](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-land) |
| **Open-Meteo API** | AWS | ~1km | Weather forecasts, historical data | [Open-Meteo](https://open-meteo.com/) |
| **NOAA GFS** | NOAA | 0.25° | Global forecasts up to 16 days | [AWS Registry](https://registry.opendata.aws/noaa-gfs-bdp-pds/) |

### 10.4 Soil Data (Critical for Parametric Insurance)

| Dataset | Source | Resolution | Focus | Access |
| :--- | :--- | :--- | :--- | :--- |
| **iSDAsoil** | iSDA/AWS | 30m | **Africa-specific** - pH, nutrients, texture, moisture | [iSDAsoil](https://www.isda-africa.com/isdasoil/) / [AWS](https://registry.opendata.aws/isdasoil/) |
| **SoilGrids250m** | ISRIC | 250m | Global soil properties | [GEE: ISRIC/SoilGrids250m](https://developers.google.com/earth-engine/datasets/catalog/ISRIC_SoilGrids250m_v2_0) |
| **AfSIS Soil Chemistry** | AWS | Point data | Soil spectral data for Africa | [AWS Registry](https://registry.opendata.aws/afsis/) |
| **OpenLandMap Soil** | GEE | 250m | Water content, bulk density | [GEE Catalog](https://developers.google.com/earth-engine/datasets/tags/openlandmap) |

### 10.5 Cropland & Agriculture-Specific

| Dataset | Source | Resolution | Description | Access |
| :--- | :--- | :--- | :--- | :--- |
| **DE Africa Cropland Extent** | AWS | 10m | Africa cropland mapping (2019) | [AWS Registry](https://registry.opendata.aws/deafrica-crop-extent/) |
| **ESA WorldCover** | AWS | 10m | Global land cover including cropland | [AWS Registry](https://registry.opendata.aws/esa-worldcover-vito/) |
| **IWMI Rainfed/Irrigated Cropland** | AWS | 30m | Africa irrigation status | [AWS Registry](https://registry.opendata.aws/cropland_partitioining/) |
| **Africa Field Boundary Labels** | AWS | Vector | Training data for ML models | [AWS Registry](https://registry.opendata.aws/africa-field-boundary-labels/) |

### 10.6 Market & Food Price Data

| Dataset | Source | Format | Coverage | Access |
| :--- | :--- | :--- | :--- | :--- |
| **WFP Food Prices** | HDX/WFP | CSV | Kenya markets since 2006 | [HDX](https://data.humdata.org/dataset/wfp-food-prices-for-kenya) |
| **FAOSTAT** | FAO | API/CSV | Production, trade, prices | [FAOSTAT](https://www.fao.org/faostat/en/#data) |
| **Kenya Agriculture Data** | World Bank | CSV | Rural development indicators | [HDX](https://data.humdata.org/dataset/world-bank-agriculture-and-rural-development-indicators-for-kenya) |
| **Kenya Open Data** | KNBS | Various | National statistics | [Kenya Open Data](https://kenya.opendataforafrica.org/) |

### 10.7 Drought & Disaster Monitoring

| Dataset | Source | Resolution | Description | Access |
| :--- | :--- | :--- | :--- | :--- |
| **IGAD Combined Drought Indicator** | HDX/ICPAC | GeoTIFF | East Africa drought monitoring (dekadal) | [HDX](https://data.humdata.org/dataset/igad-region-dekadal-combined-drought-indicator-cdi-2025) |
| **ASAP Hotspots** | JRC | CSV | Agricultural production anomalies | [HDX](https://data.humdata.org/dataset/asap-hotspots-monthly) |
| **DE Africa NDVI Anomaly** | AWS | 30m | Vegetation stress detection | [AWS Registry](https://registry.opendata.aws/deafrica-ndvi_anomaly/) |
| **Global Flood Database** | GEE | 250m | Historical flood events (2000-2018) | [GEE Catalog](https://developers.google.com/earth-engine/datasets/catalog/GLOBAL_FLOOD_DB_MODIS_EVENTS_V1) |

### 10.8 Administrative Boundaries (Kenya)

| Dataset | Source | Description | Access |
| :--- | :--- | :--- | :--- |
| **GADM** | gadm.org | Kenya admin boundaries (L0-L3: Country → County → Sub-county) | [GADM](https://gadm.org/download_country.html) |
| **HDX Kenya CODs** | HDX | Common Operational Datasets | [HDX Kenya](https://data.humdata.org/group/ken) |
| **FAO GAUL** | GEE | Global administrative boundaries | [GEE: FAO/GAUL](https://developers.google.com/earth-engine/datasets/catalog/FAO_GAUL_2015_level2) |

### 10.9 Data Access Strategy

#### Primary Access Methods
```
┌─────────────────────────────────────────────────────────────────────┐
│                     DATA ACCESS ARCHITECTURE                        │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  Google Earth Engine ──────► Sentinel-2, MODIS, CHIRPS, ERA5       │
│  (JavaScript/Python API)     (Best for processing & analysis)       │
│                                                                     │
│  AWS Open Data ────────────► Digital Earth Africa products          │
│  (S3 / STAC API)             (Cloud-optimized, Africa-specific)     │
│                                                                     │
│  Copernicus CDS ───────────► ERA5-Land hourly/daily                 │
│  (Python API)                (High-resolution climate reanalysis)   │
│                                                                     │
│  Direct Download ──────────► CHIRPS, iSDAsoil, WFP Prices           │
│  (HTTP/FTP)                  (Static datasets, CSV/GeoTIFF)         │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

#### MVP Priority Datasets (Hackathon Focus)

For the target counties (**Nakuru, Nyandarua, Narok, Kajiado**), prioritize:

| Priority | Dataset | Purpose | Trigger Type |
| :--- | :--- | :--- | :--- |
| 🥇 **P0** | CHIRPS | Rainfall anomaly detection | Parametric (Drought) |
| 🥇 **P0** | ERA5-Land Soil Moisture | Soil water stress | Parametric (Drought) |
| 🥈 **P1** | Sentinel-2 NDVI | Crop health monitoring | Early Warning |
| 🥈 **P1** | WFP Food Prices | Market timing signals | Market Intelligence |
| 🥉 **P2** | iSDAsoil | Baseline soil conditions | Model Calibration |
| 🥉 **P2** | IGAD CDI | Drought severity validation | Cross-validation |

#### Example: Google Earth Engine Data Ingestion
```javascript
// Example: Get CHIRPS rainfall for Nakuru County
var nakuru = ee.FeatureCollection('FAO/GAUL/2015/level2')
  .filter(ee.Filter.eq('ADM2_NAME', 'Nakuru'));

var chirps = ee.ImageCollection('UCSB-CHG/CHIRPS/DAILY')
  .filterDate('2025-01-01', '2025-12-31')
  .filterBounds(nakuru);

var monthlyRain = chirps.sum().clip(nakuru);
Map.addLayer(monthlyRain, {min: 0, max: 1000, palette: ['white', 'blue']}, 'Annual Rainfall');
```

### 10.10 Data Licensing Summary

| Dataset | License | Commercial Use |
| :--- | :--- | :--- |
| Sentinel-2 | CC-BY-SA 3.0 IGO | ✅ Yes (with attribution) |
| CHIRPS | Public Domain (CC0) | ✅ Yes |
| ERA5-Land | CC-BY 4.0 | ✅ Yes (with attribution) |
| iSDAsoil | CC-BY 4.0 | ✅ Yes (with attribution) |
| WFP Food Prices | CC-BY-IGO | ✅ Yes (with attribution) |
| Digital Earth Africa | CC-BY 4.0 | ✅ Yes (with attribution) |

> **Note:** All recommended datasets are **free and open** for commercial and non-commercial use with proper attribution.





