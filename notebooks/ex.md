# SuezPulse — Data Exploration & Initial Profiling (EDA)

## Overview
This document summarizes the initial Exploratory Data Analysis (EDA) and data quality checks performed on the raw maritime traffic dataset (`Daily_Chokepoints_Data` from the ArcGIS REST API) before building the ingestion and transformation pipeline.

---

## Key Findings (Initial Data Profiling)

### 1. Date & Temporal Integrity
* **Uniqueness:** The total row count matches the count of unique dates (`row_count == unique_dates`), confirming that each record represents a single, distinct day with no duplicate date entries.
* **Format & Timezone:** Dates are recorded in **UTC** as pure date values without timestamp components (`YYYY-MM-DD`).

### 2. Completeness & Value Validity
* **Zero Missing Values:** No `NULL` or missing values were detected across any column in the entire table.
* **Non-Negative Values:** All numerical columns (vessel counts and capacities) contain strictly non-negative values (`>= 0`).
* **Logical Vessel Counts:** Daily vessel transit counts (`n_*` columns) fall within realistic operational ranges for maritime chokepoints.

### 3. Business Logic & Schema Observations
* **Vessel Count Aggregation (`n_total`):** The total vessel count represents the sum of all vessel categories **excluding** cargo vessels (`n_cargo`).
* **Capacity Metric (`capacity*`):** The exact definition/unit of the total capacity fields is still under investigation (pending verification of whether it represents Gross Tonnage, Deadweight Tonnage, or TEU, and how individual category capacities roll up into total capacity).

---

## Next Steps (Pre-Pipeline Verification Checklist)
Before locking the schema and moving to the automated ingestion/Silver layer, the following checks are required:
- [ ] **Date Continuity (Gap Analysis):** Verify if there are any missing calendar days between `min(date)` and `max(date)`.
- [ ] **Capacity Roll-Up & Unit Verification:** Check the mathematical relationship between `capacity_total` and individual vessel capacity columns (`capacity_tanker`, `capacity_container`, etc.), and confirm the measurement unit from the API metadata.
- [ ] **Chokepoint / Port Scope:** Confirm whether the extracted slice covers a single chokepoint (`portid` / `portname`, e.g., Suez Canal) or multiple ports, and ensure uniqueness is checked on `(date, portid)` if multiple ports exist.
- [ ] **Outlier & Spike Detection:** Inspect extreme min/max days to distinguish real maritime events (e.g., canal blockages or seasonal peaks) from API anomalies.
- [ ] **Schema & Data Type Lock:** Finalize strict data types (`DATE`, `INT`, `FLOAT`) and `pytest` data quality rules based on these findings.