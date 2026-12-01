Nigeria Air Quality Analysis: PM2.5 in Lagos

Project Overview

This project explores air quality measurements in Lagos, Nigeria, using Python. It focuses on analysing PM2.5 (fine particulate matter) concentrations, identifying high pollution readings, and examining monthly air quality trends.

The goal is to use data analysis and visualization to understand patterns in air pollution and communicate findings clearly.

Tools and Technologies

- Python
- Pandas
- Matplotlib
- VS Code

Key Analysis

The project includes:

1. Data loading and inspection
2. Data cleaning and date conversion
3. Statistical analysis of PM2.5 measurements
4. Monthly average PM2.5 analysis
5. Identification of readings above 100 µg/m³
6. Identification of the 10 highest PM2.5 readings
7. Data visualization using charts

Key Findings

Measurement| Result
Average PM2.5| 44.05 µg/m³
Maximum PM2.5| 283.10 µg/m³
Minimum PM2.5| 1.20 µg/m³
Median PM2.5| 41.26 µg/m³
Standard deviation| 18.72 µg/m³
Readings above 100 µg/m³| 129

The monthly analysis covers July 2025 to June 2026.

Visualizations

The project includes:

- PM2.5 measurements over time
- Monthly average PM2.5 concentrations
- The 10 highest recorded PM2.5 readings

Project Structure

nigeria-air-quality-analysis/
│
├── main.py
├── lagos_pm25_recent.csv
├── high_pm25_readings.csv
├── lagos_pm25_trend.png
├── monthly_pm25_analysis.png
└── README.md

Dataset Source & Attribution

The PM2.5 dataset used in this project was obtained from the "Air Quality Data Analysis with Python repository" (https://github.com/rwpinder/tutorial-air-quality-data-analysis).

- Dataset: "lagos_pm25_recent.csv"
- Monitoring location: Oshodi Bus Terminal, Lagos, Nigeria
- Data platform: OpenAQ
- Original measurement provider: AirGradient network
- Measurement period: July 2025 – June 2026

The measurements were aggregated and republished by OpenAQ. The dataset documentation states that the data carries the licence of its original provider. Please consult the "OpenAQ data licensing documentation" (https://docs.openaq.org/about/licenses) before redistributing the dataset.

Suggested attribution: PM2.5 data via OpenAQ (openaq.org), original measurements by the AirGradient network.

Data Limitations

- The dataset represents measurements from one monitoring location: Oshodi Bus Terminal, Lagos.
- It should not be interpreted as representing air quality across the entire city of Lagos.
- The dataset contains gaps in its hourly measurements.
- The measurements come from a low-cost optical sensor, which may experience drift or differ from reference-grade monitoring instruments.

These limitations should be considered when interpreting the results and drawing conclusions.

Conclusion

This project demonstrates how Python can be used to explore environmental datasets, identify high pollution readings, calculate statistical summaries, and visualize air quality trends.

It is part of my journey in Data Analysis, Machine Learning, and the application of programming to real-world problems.

Author

Isa Mercy 

Aspiring Data Analyst | Machine Learning Enthusiast | Geophysics Student

GitHub: "@Isamercy" (https://github.com/Isamercy)

## Visual Results

### PM2.5 Trend in Lagos
![PM2.5 Trend](lagos_pm25_trend.png)

### Monthly Average PM2.5
![Monthly PM2.5 Analysis](monthly_pm25_analysis.png)

## Project Status
Dataset uploaded and analysis script tested successfully.

