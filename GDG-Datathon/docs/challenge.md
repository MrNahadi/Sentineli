# Hackathon Project Brief: AI4SU Challenge 2

## 1. Project Overview
**Challenge:** AI for Climate Risk Modelling and Market Intelligence for Smallholder Farmers  
**Goal:** Develop an AI-driven agricultural intelligence platform that links early-warning systems, parametric insurance triggers, or market forecasts to help farmers adapt to climate shocks.  
**Target Region:** Kenya (Focus counties: Nakuru, Nyandarua, Narok, Kajiado).

---

## 2. Problem Statement
Smallholder farmers in Africa rely on rain-fed agriculture and are vulnerable to:
* **Climate Shocks:** Irregular rainfall, droughts, and flash floods.
* **Information Gaps:** Lack of timely data leads to poor planting decisions and post-harvest losses.
* **Financial Exclusion:** Traditional insurance is too slow (manual assessments) and expensive, leaving farmers without a safety net when crops fail.

**The "How Might We":**
How might we use geospatial data and AI to help farmers anticipate, plan, and adapt by providing predictive insights and rapid compensation mechanisms?

---

## 3. Target Audience & User Stories
We must design for **rain-fed smallholder farmers**, but also consider secondary users like cooperatives and extension officers.

* **The Farmer (Maize/Vegetables):** Needs early warnings for dry spells to adjust planting and market forecasts to know where to sell for the best price.
* **The Cooperative Leader:** Needs yield-risk maps to negotiate fair insurance premiums for members.
* **The Extension Officer:** Needs soil moisture and vegetation data overlays to give accurate, localized advice.

---

## 4. Select Your Track
*Choose one of the following tracks to focus the MVP.*

### Option A: AI for Climate-Risk Modelling & Insurance Triggers (Track 1)
* **Core Task:** Build a model to monitor environmental anomalies (drought/flood) and simulate automatic insurance payouts.
* **Key Data:** Satellite imagery (NDVI), Weather data (CHIRPS, ERA5), Soil moisture.
* **Output:** A dashboard visualizing risk that triggers a "payout" when a specific threshold is breached (Parametric Insurance).

### Option B: AI-Powered Market & Yield Intelligence (Track 2)
* **Core Task:** Build a forecasting model to predict market dynamics (supply/demand/price).
* **Key Data:** Historical prices, Yield estimates, Satellite acreage data.
* **Output:** A map or SMS interface telling farmers *where* and *when* to sell to maximize returns.

---


## 5. Key Constraints & Requirements
* **Inclusivity:** The solution must be accessible to women and youth.
* **Language:** Support for local languages (Swahili, Kalenjin, Kikuyu, Maasai) via text or Voice-AI.
* **Connectivity:** Must function in low-bandwidth or offline environments.
* **Ethics:** Explainable AI (users must understand *why* a payout was triggered or denied) and clear data consent protocols.

## 7. Judging Criteria (Checklist)
1.  [ ] **Ethical Data Use:** Did we cite our open-source data?
2.  [ ] **Fairness:** Is the model biased against certain regions?
3.  [ ] **Transparency:** Can a non-expert understand the trigger logic?
4.  [ ] **Prototype:** Is there a working model (not just a slide deck)?
5.  [ ] **Novelty:** Is it an original idea or an improvement to a current idea/project?