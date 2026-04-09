# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Purpose

This is a data and visualization repository for **Every** — an AI media and product studio. It contains survey/NPS data and standalone HTML dashboards to analyze and present that data.

## Repository Structure

- `nps_and_descriptions_only.csv` — 195 NPS responses (score + free-text description of Every)
- `dashboard.html` — Standalone Chart.js dashboard visualizing Typeform community survey responses (25 of 63 responses analyzed)

## Dashboards

Dashboards are **standalone HTML files** with no build step. They load Chart.js from CDN (`https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js`) and require an internet connection to render charts. Open directly in a browser.

When creating new dashboards, follow the pattern in `dashboard.html`:
- Inline all CSS and JS in a single `.html` file
- Use `Chart.js` for all visualizations
- Include a data note if working from a partial dataset
- Sections: KPI cards → charts → key takeaways → notable quotes

## Data

`nps_and_descriptions_only.csv` columns:
- `NPS Score` — integer 0–10
- `How would you describe Every?` — free-text response

NPS promoters = 9–10, passives = 7–8, detractors = 0–6. Net score = % promoters − % detractors.
