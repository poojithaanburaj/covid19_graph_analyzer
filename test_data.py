import pandas as pd
import matplotlib.pyplot as plt
data= pd.read_csv("owid-covid-data.csv")
india = data[data["location"] == "India"]
plt.figure(figsize=(10,6))
plt.plot(india["date"], india["total_cases"])

plt.title("COVID-19 Total Cases in India")
plt.xlabel("Date")
plt.ylabel("Total Cases")
plt.show()