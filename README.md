# Small README about my project CHF / EUR Exchange Rate Project
# Author: Elia Mazza 

# Overview
This Python project retrieves, analyzes, and visualizes the CHF/EUR exchange rate over the time period choosen form the user.  

# Purpose
- Analyze CHF/EUR exchange rates over custom historical periods  
- Practice API-based data retrieval and basic statistical analysis  
- Provide a clear and fast visualization of exchange-rate movements  

The project focuses on key historical periods such as the introduction of the euro, the 2008 financial crisis, and Swiss National Bank exchange-rate policies.

# Input Constraints
The program enforces the following constraints on user input:
- Dates must be entered in the format YYYY-MM-DD
- Dates cannot be earlier than 1999-01-01
- Dates cannot be in the future
- The start date must be before the end date
- Invalid inputs trigger error messages and require to enter agian the inputs 

# Method
Exchange-rate data is retrieved from the Frankfurter Exchange Rate API (ECB-based, no API key required).  
The program validates user input, converts the retrieved JSON data into a structured dataset, computes key statistics 
- minimum
- maximum
- average
- last exchange rate 
- generates a line plot.

# output
- Terminal summary of key CHF/EUR exchange rate statistics  
- Line chart visualizing the exchange rate trend over the selected period  

  

