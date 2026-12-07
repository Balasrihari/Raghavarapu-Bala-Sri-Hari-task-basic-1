# Analyze Daily Weather Data

Beginner data analytics project using Python, NumPy, Pandas, Matplotlib and Seaborn.

## Objective
Explore daily temperature, precipitation and relative humidity. Clean data, compute statistics and explain trends using charts.

## Dataset and source
- Included: `data/sample_weather.csv` is generated synthetic practice data for 2025 with intentional duplicates, missing and invalid values. It is NOT real weather.
- Real-data option: `python download_weather.py` fetches daily historical reanalysis estimates for Vijayawada, India, January–December 2025, from [Open-Meteo](https://open-meteo.com/en/docs/historical-weather-api). Open-Meteo provides model-based historical estimates, not direct station measurements. The request URL is saved in `data/source.txt`.
- Columns: `date` (YYYY-MM-DD), `temperature_c` (daily mean °C), `precipitation_mm` (daily total mm), `humidity_pct` (daily mean %).

## Run locally
Open a terminal in this project folder.
```bash
python -m venv .venv
```
Windows: `.venv\Scripts\activate` (Command Prompt), or `.venv\Scripts\Activate.ps1` (PowerShell). macOS/Linux: `source .venv/bin/activate`.
```bash
python -m pip install -r requirements.txt
python download_weather.py
python -m notebook
```
The download requires internet. If it fails, you can run the notebook with the synthetic sample for practice; retry downloading before submitting real-data findings. Open `weather_analysis.ipynb`, restart the kernel and Run All. The notebook automatically selects real data if present and regenerates all output files.

## Method
1. Load and inspect the CSV.
2. Convert types, remove duplicate dates, flag physically invalid values, interpolate short temperature/humidity gaps; retain missing rainfall.
3. Compute descriptive and monthly statistics and IQR flags; retain plausible extremes.
4. Plot trends, distributions, correlations and a scatterplot.
5. Validate results and generate plain-language findings.

## Results
See [insights](outputs/insights.txt), [summary statistics](outputs/summary_statistics.csv), [monthly summary](outputs/monthly_summary.csv) and the seven charts in `outputs/`. The included results initially describe synthetic data. Replace them by rerunning with real data before claiming real-world findings.

![Temperature trend](outputs/01_temperature_trend.png)
![Monthly precipitation](outputs/04_monthly_precipitation.png)

## Submission checklist
- [ ] Download real data and rerun all cells if real data is expected.
- [ ] Read the findings; write your own interpretation of the main patterns.
- [ ] Create a public GitHub repository named `daily-weather-analysis`.
- [ ] Upload notebook, data, outputs, download script, requirements and README.
- [ ] Verify the notebook and images are visible on GitHub and submit the repository URL.

## Limitations
Missing precipitation may understate totals. Correlations are descriptive, not causal. One year is insufficient for long-term climate conclusions. A machine learning model is not needed for the stated EDA objective.
