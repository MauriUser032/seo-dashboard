# SEO & Marketing Dashboard (Synthetic Data)

## Project Overview
This project is a **SEO and Marketing Analytics Dashboard** built using synthetic datasets to simulate real-world Search Console and Ads metrics.  
The goal is to demonstrate skills in **data visualization, KPI analysis, and dashboard design** using Tableau Public.

The dashboard provides insights into:

- Top queries and keywords by impressions
- CTR trends vs. search position
- Traffic distribution across channels, countries, and devices
- Paid campaign performance and ROI estimation
- Detection of keyword cannibalization across multiple pages

---

## Datasets

### 1. Search Console Data
- File: `data/search_console_synth.csv`  
- Columns:
  - `date`, `query`, `page`, `country`, `device`, `channel` (Organic / Paid / Referral / Social / Email)
  - `impressions`, `clicks`, `ctr`, `position`, `avg_cpc`, `cost`, `conversions`, `revenue`
- Notes: Synthetic data simulating typical Google Search Console metrics over ~90 days.

### 2. Ads Campaign Data
- File: `data/ads_synth.csv`  
- Columns:
  - `date`, `campaign`, `ad_group`, `keyword`, `device`, `country`
  - `impressions`, `clicks`, `ctr`, `avg_cpc`, `cost`, `conversions`
- Notes: Synthetic paid campaign metrics with realistic CTR, CPC, and conversion rates.

> Both datasets were generated with Python using probabilistic distributions to mimic real-world behavior.

---

## Dashboard Overview

The dashboard was created in **Tableau Public** (or Tableau Desktop) and includes the following views:

1. **Top Queries by Impressions (Bar Chart)**
2. **Conversions vs Impressions (Scatterplot)**
3. **CTR promedio por Page (Bar Chart)**
4. **Query VS Page**

**Global filters and parameters used:**
- Date range
- Country
- Device
- Channel
- Top N (parameter controlling top queries displayed)

---

## How to Use

1. **Open Tableau Public or Tableau Desktop**.
2. **Load the CSV files** from the `data/` folder.
3. Connect the datasets and create the calculated fields
4. Build the visualizations as described above.
5. Combine the sheets into a **dashboard** and apply global filters.

---

## Insights and Highlights
- Identify queries with high impressions but low CTR — opportunities for optimization.
- Compare Organic vs Paid performance across countries and devices.
- Analyze paid campaign ROI and conversion trends.
- Detect keyword cannibalization to improve SEO strategy.
- Observe trends in CTR vs Position to prioritize content improvements.

> Note: CSV files are synthetic and safe to share. The Tableau workbook `.twbx` contains the dashboard with embedded data.

---

## How to Reproduce the Data
The synthetic datasets can be regenerated using the Python script:
> scripts/generate_synthetic_seo_data.py

## License
MIT License — free to use for portfolio and demonstration purposes.