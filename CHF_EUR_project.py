#---------------------------------------------
# Group Project - Skills: Introduction to Programming 
# Title: CHF TO EUR EXCHANGE RATE ANALYSIS
# Author: Elia Mazza
# Program: Phyton 
#---------------------------------------------

# Import libraries for retriving data, processing, plotting
import requests
import pandas as pd
import matplotlib.pyplot as plt 
from datetime import date

# This following block of code ensures that:
    # format is YYYY-MM-DD
    # date is not before 1999 (start of the EURO)
    # date is not in the future
    # start date is earlier than or equal to the end date
def ask_dates():
    min_allowed = pd.Timestamp("1999-01-01")
    today = pd.Timestamp(date.today())

    def read_one(label: str) -> str:
        while True:
            s = input(f"{label} (YYYY-MM-DD): ").strip()

# Try to convert the user input into a date -> if the input is invalid, pandas assigns "Not a Time" instead of stopping the loop
            ts = pd.to_datetime(s, errors="coerce")
            if pd.isna(ts):
                print("Error :( please enter a valid date in the format: YYYY-MM-DD")
                continue
# I added constraint to check dates are within allowed range
            if ts < min_allowed:
                print("Error :( please enter a date on or after 1999-01-01")
                continue
# I check that the date is not in the future 
            if ts > today:
                print(f"Error :( please enter a date on or before today ({today.date()}).")
                continue

            return s

# Asking for both dates and I check that the start date is not later than the end date
    while True:
        start = read_one("Start date")
        end = read_one("End date")

        start_ts = pd.to_datetime(start)
        end_ts = pd.to_datetime(end)

        if start_ts > end_ts:
            print("Error: start date must be earlier than or equal to end date. Please re-enter both dates.")
            continue

        return start, end

# Printing a welcome message and asking the user for the 2 dates to analyze 
print("Hi :) you are now analyzing CHF-EUR per 1 EUR and creating a plot!")
start_date, end_date = ask_dates()

# I Retrieve exchange-rate data from the Frankfurter API. This API is used because it provides clean JSON data without requiring authentication or an API key.
url = f"https://api.frankfurter.app/{start_date}..{end_date}"
params = {"from": "CHF", "to": "EUR"}
r = requests.get(url, params=params)
r.raise_for_status()
data = r.json()

# Convert the JSON into a pandas DataFrame with one row per date and the related exchange rate
rates = data["rates"]  
rows = []
for d, val in rates.items():
    rows.append({"date": d, "chf_eur": val["EUR"]})

df = pd.DataFrame(rows)
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values("date")

#I Compute basic descriptive statistics to summarize the exchange-rate trend over the selected period
min_rate = df["chf_eur"].min()
max_rate = df["chf_eur"].max()
avg_rate = df["chf_eur"].mean()
last_rate = df["chf_eur"].iloc[-1]

# Print all the results to the user with 3 digit number after the decimal point
print("Results")
print(f"Period: {start_date} to {end_date}")
print(f"Min CHF/EUR: {min_rate:.3f}")
print(f"Max CHF/EUR: {max_rate:.3f}")
print(f"Avg CHF/EUR: {avg_rate:.3f}")
print(f"Last available rate: {last_rate:.3f}")

# I print a final message to the user explaining that the plot is interactive 
print("Well done!!! You can now explore the graph by moving the mouse along the curve, you can observe the exact exchange-rate value for each date.")

# Visualization: creating a plot to analyze trends and fluctuations
# create a new figure, plot data trend, add title and labels, adjust layout and print the plot
plt.figure()
plt.plot(df["date"], df["chf_eur"])
plt.title("CHF/EUR exchange rate ")
plt.xlabel("Date")
plt.ylabel("CHF per 1 EUR")
plt.tight_layout()
plt.show()