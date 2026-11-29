import pandas as pd

# Load the air quality dataset
df = pd.read_csv("lagos_pm25_recent.csv")

# Display the first five rows
print(df.head())

# Display dataset dimensions
print("\nDataset shape:")
print(df.shape)

# Display column information
print("\nDataset information:")
print(df.info())

# Check for missing values
print("\nMissing values:")
print(df.isnull().sum())


# Basic statistical summary
print("\nStatistical Summary:")
print(df["pm25_value"].describe())

# Check for duplicate records
print("\nDuplicate records:")
print(df.duplicated().sum())

# Convert datetime column to datetime format
df["datetime"] = pd.to_datetime(df["datetime"])

# Display earliest and latest dates
print("\nDate Range:")
print("Start:", df["datetime"].min())
print("End:", df["datetime"].max())



import matplotlib.pyplot as plt

# Plot PM2.5 levels over time
plt.figure(figsize=(12, 5))

plt.plot(
    df["datetime"],
    df["pm25_value"],
    linewidth=0.7
)

plt.title("PM2.5 Air Quality Measurements in Lagos")
plt.xlabel("Date")
plt.ylabel("PM2.5 Concentration (µg/m³)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("lagos_pm25_trend.png", dpi=300)
#plt.show()


# Calculate key PM2.5 statistics

average_pm25 = df["pm25_value"].mean()
maximum_pm25 = df["pm25_value"].max()
minimum_pm25 = df["pm25_value"].min()
median_pm25 = df["pm25_value"].median()
std_pm25 = df["pm25_value"].std()

print("\nAIR QUALITY ANALYSIS RESULTS")
print("----------------------------")
print(f"Average PM2.5: {average_pm25:.2f} µg/m³")
print(f"Maximum PM2.5: {maximum_pm25:.2f} µg/m³")
print(f"Minimum PM2.5: {minimum_pm25:.2f} µg/m³")
print(f"Median PM2.5: {median_pm25:.2f} µg/m³")
print(f"Standard Deviation: {std_pm25:.2f} µg/m³")



# Monthly average PM2.5 analysis

df["month"] = df["datetime"].dt.to_period("M")

monthly_avg = df.groupby("month")["pm25_value"].mean()

print("\nMONTHLY AVERAGE PM2.5")
print("---------------------")
print(monthly_avg)

# Visualize monthly averages
import matplotlib.pyplot as plt

monthly_avg.plot(kind="bar", figsize=(12, 5))

plt.title("Monthly Average PM2.5 Levels in Lagos")
plt.xlabel("Month")
plt.ylabel("Average PM2.5 (µg/m³)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("monthly_pm25_analysis.png", dpi=300)
plt.show()


# Identify unusually high PM2.5 readings

high_pollution = df[df["pm25_value"] > 100]

print("\nHIGH PM2.5 READINGS")
print("-------------------")
print("Number of readings above 100:", len(high_pollution))

print("\nFirst 10 high readings:")
print(high_pollution.head(10))

# Save high readings to CSV
high_pollution.to_csv("high_pm25_readings.csv", index=False)

top_10 = df.nlargest(10, "pm25_value")

print("/nTOP 10 HIGHEST PM2.5 READINGS")
print(top_10)



import matplotlib.pyplot as plt

top_10 = df.nlargest(10, "pm25_value")

plt.figure(figsize=(12, 6))

dates = top_10["datetime"].dt.strftime("%d %b %Y")
values = top_10["pm25_value"]

bars = plt.bar(dates, values)

plt.title("Top 10 Highest PM2.5 Readings in Lagos")
plt.xlabel("Date")
plt.ylabel("PM2.5 Concentration (µg/m³)")

plt.xticks(rotation=45)

for bar, value in zip(bars, values):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + 3,
        f"{value:.1f}",
        ha="center"
    )

plt.tight_layout()
plt.show()
