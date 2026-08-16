# Outbound Campaign Report

A lightweight Python utility designed to analyze hourly outbound campaign metrics and flag anomalies based on predefined operational thresholds. Developed as part of a technical workflow and evaluation process.

## Requirements

* **Python 3.x** (relies exclusively on built-in standard library modules: `csv`, `statistics`, `sys`, requiring no external package installations like pandas).

## Project Structure

* `campaign_report.py` — The main processing script that handles data ingestion, median calculation, and threshold filtering.
* `AI_LOG.md` — Log detailing AI assistant interactions, prompts used, and critical code verification steps.
* `README.md` — Project documentation and usage instructions.
* `case4_outbound_campaign_hourly.csv` — Input dataset containing hourly campaign performance metrics.

## Usage Instructions

1. Ensure that the dataset file `case4_outbound_campaign_hourly.csv` is located in the root directory of the repository.
2. Open your terminal in the project folder and execute the script:
   ```bash
   python campaign_report.py

## Script Logic & Output

The script computes the median avg_talk_time_sec across all recorded hours and evaluates the dataset against two distinct conditions:

High Abandon Rate: Filters and displays hours where the abandonment rate (abandon_rate_pct) is strictly greater than 3%.

Talk Time Deviation: Calculates the absolute percentage deviation of each hour's average talk time from the overall median and flags instances where the deviation exceeds 40% (> 0.40).